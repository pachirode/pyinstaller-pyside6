# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["Py2ExeWidget"]

import sys
from pathlib import Path

from PySide6.QtCore import Signal, Slot
from PySide6.QtWidgets import QWidget, QMainWindow, QLabel, QPushButton, QLineEdit, QRadioButton, QButtonGroup, QCheckBox, QApplication, QVBoxLayout, QGridLayout, QHBoxLayout, QMessageBox

from constants.packaging import PackagingOpt
from uis.add_data import AddDataWindow
from uis.argument import ArgumentsBrowser
from uis.combobox import PyEnvComboBox
from uis.dialog import PkgBrowserDlg, ScriptFileDlg, InterpreterFileDlg, IconFileDlg
from uis.edit_window import MultiPkgEditWindow
from uis.pyinstaller_widget import PyinstallerOptionTable
from utils.python_env import ALL_PY_ENVS, PyEnv
from utils.validator import InterpreterValidator


class Py2ExeWidget(QWidget):
    option_selected = Signal(tuple)

    def __init__(self, parent: QMainWindow):
        super(Py2ExeWidget, self).__init__(parent)

        self.parent: QMainWindow = parent

        self.pyinstaller_option_table = PyinstallerOptionTable()
        self.pkg_browser_dlg = PkgBrowserDlg()

        # python 解释器
        self.script_path_label = QLabel()
        self.script_file_dlg = ScriptFileDlg()
        self.script_browse_btn = QPushButton()
        self.script_path_line = QLineEdit()

        # Python 解释器选择
        self.pyenv_combobox = PyEnvComboBox()
        self.pyenv_browse_btn = QPushButton()
        self.interpreter_dlg = InterpreterFileDlg()

        # 打包后输出的项目名称
        self.project_name_label = QLabel()
        self.project_name_line = QLineEdit()

        # 输出至单目录/单文件
        self.file_dir_label = QLabel()
        self.one_dir_btn = QRadioButton()
        self.one_file_btn = QRadioButton()
        self.file_dir_btn_group = QButtonGroup()

        # 添加数据与二进制文件
        self.add_data_btn = QPushButton()
        self.add_data_dlg = AddDataWindow()
        self.data_item_list: list[AddDataWindow.data_item] = []
        self.add_binary_btn = QPushButton()
        self.add_binary_dlg = AddDataWindow()
        self.binary_item_list: list[AddDataWindow.data_item] = []

        # 添加隐式导入
        self.hidden_import_btn = QPushButton()
        self.hidden_import_dlg = MultiPkgEditWindow(self.pkg_browser_dlg)
        self.hidden_import_list: list[str] = []

        # 图标
        self.icon_path_label = QLabel()
        self.icon_file_dlg = IconFileDlg()
        self.icon_browse_btn = QPushButton()
        self.icon_path_line = QLineEdit()

        # 为 stdio 启用终端
        self.console_checkbox = QCheckBox()

        # 清理缓存与临时文件
        self.clean_checkbox = QCheckBox()

        # 预览生成的PyInstaller打包指令
        self.pyinstaller_args_browser = ArgumentsBrowser()

        # 打包按钮
        self.run_packaging_btn = QPushButton()

        self._setup_ui()
        self._setup_layout()
        self._conn_slots()

    def _setup_ui(self):
        self.script_path_label.setText("Python script: ")
        self.script_path_line.setReadOnly(True)
        self.script_path_line.setPlaceholderText("Python entry script path")

        self.script_browse_btn.setText("Browse")
        self.script_browse_btn.setFixedWidth(80)

        self.pyenv_browse_btn.setText("Browse")
        self.pyenv_browse_btn.setFixedWidth(80)

        self.project_name_label.setText("App Name: ")
        self.project_name_line.setPlaceholderText("Bundled app name")

        self.file_dir_label.setText("Folder / File: ")
        self.one_dir_btn.setText("One Folder")
        self.one_dir_btn.setChecked(True)
        self.one_file_btn.setText("One File")
        self.file_dir_btn_group.addButton(self.one_dir_btn, 0)
        self.file_dir_btn_group.addButton(self.one_file_btn, 1)

        self.add_data_btn.setText("Add Data Files")
        self.add_binary_btn.setText("Add Binary Files")
        self.add_data_dlg.setWindowTitle("Add Data Files")
        self.add_binary_dlg.setWindowTitle("Add Binary Files")

        self.hidden_import_btn.setText("Hidden Import")
        self.hidden_import_dlg.setWindowTitle("Hidden Import")

        self.icon_path_label.setText("App Icon: ")
        self.icon_path_line.setReadOnly(True)
        self.icon_path_line.setPlaceholderText("Path to icon file")
        self.icon_browse_btn.setText("Browse")
        self.icon_browse_btn.setFixedWidth(80)

        self.console_checkbox.setText("Open a console window for standard I/O")
        self.console_checkbox.setChecked(True)

        self.clean_checkbox.setText("Clean")
        self.clean_checkbox.setChecked(False)
        self.pyinstaller_args_browser.setMaximumHeight(80)

        self.run_packaging_btn.setText("Bundle!")
        self.run_packaging_btn.setEnabled(False)

        if self.pyinstaller_option_table.option_dict:
            opt = self.pyinstaller_option_table.option_dict
            self.project_name_label.setToolTip(opt["-n NAME, --name NAME"])
            self.one_dir_btn.setToolTip(opt["-D, --onedir"])
            self.one_file_btn.setToolTip(opt["-F, --onefile"])
            self.add_data_btn.setToolTip(opt["--add-data SOURCE:DEST"])
            self.add_binary_btn.setToolTip(opt["--add-binary SOURCE:DEST"])
            self.hidden_import_btn.setToolTip(opt["--hidden-import MODULENAME, --hiddenimport MODULENAME"])
            self.icon_path_label.setToolTip(opt['-i <FILE.ico or FILE.exe,ID or FILE.icns or Image or \"NONE\">, --icon <FILE.ico or FILE.exe,ID or FILE.icns or Image or \"NONE\">'])
            self.console_checkbox.setToolTip(opt["-c, --console, --nowindowed"])
            self.clean_checkbox.setToolTip(opt["--clean"])

    def _setup_layout(self):
        main_layout = QVBoxLayout()

        script_layout = QGridLayout()
        script_layout.addWidget(self.script_path_label, 0, 0, 1, 2)
        script_layout.addWidget(self.script_path_line, 1, 0)
        script_layout.addWidget(self.script_browse_btn, 1, 1)

        pyenv_layout = QHBoxLayout()
        pyenv_layout.addWidget(self.pyenv_combobox)
        pyenv_layout.addWidget(self.pyenv_browse_btn)

        name_layout = QVBoxLayout()
        name_layout.addWidget(self.project_name_label)
        name_layout.addWidget(self.project_name_line)

        file_dir_layout = QGridLayout()
        file_dir_layout.addWidget(self.file_dir_label, 0, 0, 1, 2)
        file_dir_layout.addWidget(self.one_dir_btn, 1, 0)
        file_dir_layout.addWidget(self.one_file_btn, 1, 1)

        add_btn_layout = QHBoxLayout()
        add_btn_layout.addWidget(self.add_data_btn)
        add_btn_layout.addWidget(self.add_binary_btn)

        icon_layout = QGridLayout()
        icon_layout.addWidget(self.icon_path_label, 0, 0, 1, 2)
        icon_layout.addWidget(self.icon_path_line, 1, 0)
        icon_layout.addWidget(self.icon_browse_btn, 1, 1)

        main_layout.addSpacing(10)
        main_layout.addLayout(script_layout)
        main_layout.addLayout(pyenv_layout)
        main_layout.addStretch(10)
        main_layout.addLayout(name_layout)
        main_layout.addStretch(10)
        main_layout.addLayout(icon_layout)
        main_layout.addStretch(10)
        main_layout.addLayout(file_dir_layout)
        main_layout.addStretch(10)
        main_layout.addLayout(add_btn_layout)
        main_layout.addStretch(10)
        main_layout.addWidget(self.hidden_import_btn)
        main_layout.addStretch(10)
        main_layout.addWidget(self.console_checkbox)
        main_layout.addStretch(10)
        main_layout.addWidget(self.clean_checkbox)
        main_layout.addStretch(10)
        main_layout.addWidget(self.pyinstaller_args_browser)
        main_layout.addWidget(self.run_packaging_btn)

        self.setLayout(main_layout)

    def _conn_slots(self):
        @Slot(str)
        def handle_script_file_selected(file_path: str):
            self.option_selected.emit((PackagingOpt.SCRIPTS_PATH, file_path))

        @Slot()
        def handle_pyenv_change():
            current_pyenv = self.pyenv_combobox.get_current_pyenv()
            self.pkg_browser_dlg.load_pkg_list(current_pyenv.installed_packages)

        @Slot()
        def handle_project_name_selected():
            project_name = self.project_name_line.text()
            self.option_selected.emit((PackagingOpt.OUT_NAME, project_name))

        @Slot(int)
        def handle_one_fd_selected(btn_id: int):
            if btn_id == 0:
                self.option_selected.emit((PackagingOpt.FD, "--onedir"))
                self.show_status_msg("Bundling into one folder.")
            elif btn_id == 1:
                self.option_selected.emit((PackagingOpt.FD, "--onefile"))
                self.show_status_msg("Bundling into one file.")

        @Slot()
        def handle_add_data_btn_clicked():
            self.add_data_dlg.load_data_item_list(self.data_item_list)
            self.add_data_dlg.show()

        @Slot(list)
        def handle_add_data_selected(data_item_list: list):
            self.data_item_list = data_item_list
            self.show_status_msg("Add data files updated.")
            self.option_selected.emit((PackagingOpt.ADD_DATA, data_item_list))

        @Slot()
        def handle_add_binary_btn_clicked():
            self.add_binary_dlg.load_data_item_list(self.binary_item_list)
            self.add_binary_dlg.show()

        @Slot(list)
        def handle_add_binary_selected(binary_item_list: list):
            self.binary_item_list = binary_item_list
            self.show_status_msg("Add binary files updated.")
            self.option_selected.emit((PackagingOpt.ADD_BINARY, binary_item_list))

        @Slot()
        def handle_hidden_import_btn_clicked():
            self.hidden_import_dlg.show()

        @Slot(list)
        def handle_hidden_import_selected(hidden_import_list: list[str]):
            self.hidden_import_list = hidden_import_list
            self.show_status_msg("Hidden import updated.")
            self.option_selected.emit((PackagingOpt.HIDDEN_IMPORT, hidden_import_list))

        @Slot(bool)
        def handle_clean_selected(selected: bool):
            if selected:
                self.option_selected.emit((PackagingOpt.CLEAN, "--clean"))
                self.show_status_msg("Clean cache and remove temporary files before building.")
            else:
                self.option_selected.emit((PackagingOpt.CLEAN, ""))
                self.show_status_msg("Will not delete cache and temporary files.")

        @Slot(str)
        def handle_interpreter_file_selected(file_path: str):
            interpreter_path = Path(file_path).absolute()

            for pyenv in ALL_PY_ENVS:
                if str(interpreter_path) in pyenv.exe_path:
                    return

            if InterpreterValidator.validate(interpreter_path):
                new_pyenv = PyEnv(interpreter_path, None)

                if not new_pyenv.pkg_installed("pyinstaller"):
                    result = QMessageBox.warning(
                        self,
                        "Warning",
                        "Pyinstaller doesn't seem to be installed in this Python environment",
                        QMessageBox.StandardButton.Ok,
                    )
                    if result == QMessageBox.StandardButton.Ok:
                        return

                ALL_PY_ENVS.append(new_pyenv)
                new_item = self.pyenv_combobox.gen_item(new_pyenv)
                self.pyenv_combobox.addItem(new_item, len(ALL_PY_ENVS) - 1)
                self.pyenv_combobox.setCurrentIndex(self.pyenv_combobox.count() - 1)
            else:
                self.interpreter_dlg.close()
                result = QMessageBox.critical(
                    self,
                    "Error",
                    "The selection is not a valid Python interpreter, please reselect it!",
                    QMessageBox.StandardButton.Cancel,
                    QMessageBox.StandardButton.Ok,
                )
                if result == QMessageBox.StandardButton.Ok:
                    self.interpreter_dlg.exec()

        @Slot(str)
        def handle_icon_file_selected(file_path: str):
            self.option_selected.emit((PackagingOpt.ICON_PATH, file_path))

        @Slot(bool)
        def handle_console_selected(console: bool):
            if console:
                self.option_selected.emit((PackagingOpt.CONSOLE, "--console"))
                self.show_status_msg("Terminal will be enabled.")
            else:
                self.option_selected.emit((PackagingOpt.CONSOLE, "--windowed"))
                self.show_status_msg("Terminal will not be enabled.")

        self.script_browse_btn.clicked.connect(self.script_file_dlg.open)
        self.script_file_dlg.fileSelected.connect(handle_script_file_selected)

        # 添加与选择 Python 解释器
        self.pyenv_browse_btn.clicked.connect(self.interpreter_dlg.open)
        self.interpreter_dlg.fileSelected.connect(handle_interpreter_file_selected)
        handle_pyenv_change()
        self.pyenv_combobox.currentIndexChanged.connect(handle_pyenv_change)

        self.project_name_line.editingFinished.connect(handle_project_name_selected)

        # 单目录/单文件模式
        self.file_dir_btn_group.idClicked.connect(handle_one_fd_selected)

        # 添加数据文件与二进制文件
        self.add_data_btn.clicked.connect(handle_add_data_btn_clicked)
        self.add_data_dlg.data_selected.connect(handle_add_data_selected)
        self.add_binary_btn.clicked.connect(handle_add_binary_btn_clicked)
        self.add_binary_dlg.data_selected.connect(handle_add_binary_selected)

        # 隐式导入
        self.hidden_import_btn.clicked.connect(handle_hidden_import_btn_clicked)
        self.hidden_import_dlg.items_selected.connect(handle_hidden_import_selected)

        # icon
        self.icon_browse_btn.clicked.connect(self.icon_file_dlg.open)
        self.icon_file_dlg.fileSelected.connect(handle_icon_file_selected)

        # stdio
        self.console_checkbox.toggled.connect(handle_console_selected)

        # 清理
        self.clean_checkbox.toggled.connect(handle_clean_selected)

    def show_status_msg(self, msg: str) -> None:
        self.parent.statusBar().showMessage(msg)

    @Slot(tuple)
    def handle_option_set(self, option: tuple[PackagingOpt, str]):
        option_key, option_value = option

        if option_key == PackagingOpt.SCRIPTS_PATH:
            script_path = Path(option_value)
            self.script_path_line.setText(script_path.name)
            self.show_status_msg(f"Opened script path: {str(script_path.absolute())}")
            self.add_data_dlg.set_work_dir(script_path.parent)
            self.add_binary_dlg.set_work_dir(script_path.parent)
            self.icon_file_dlg.setDirectory(str(script_path.parent.absolute()))
        elif option_key == PackagingOpt.OUT_NAME:
            self.project_name_line.setText(option_value)
            self.show_status_msg(f"The app name has been set to: {option_value}")
        elif option_key == PackagingOpt.ICON_PATH:
            icon_path = Path(option_value)
            self.icon_path_line.setText(icon_path.name)
            self.show_status_msg(f"Opened icon path: {str(icon_path.absolute())}")

    @Slot(PackagingOpt)
    def handle_option_error(self, option: PackagingOpt):
        if option == PackagingOpt.SCRIPTS_PATH:
            self.script_file_dlg.close()
            result = QMessageBox.critical(
                self,
                "Error",
                "The selection is not a valid Python script file, please reselect it!",
                QMessageBox.StandardButton.Cancel,
                QMessageBox.StandardButton.Ok,
            )
            if result == QMessageBox.StandardButton.Cancel:
                self.script_path_line.clear()
                self.project_name_line.clear()
            elif result == QMessageBox.StandardButton.Ok:
                self.script_file_dlg.exec()
        elif option == PackagingOpt.ICON_PATH:
            self.icon_file_dlg.close()
            result = QMessageBox.critical(
                self,
                "Error",
                "The selection is not a valid icon file, please re-select it!",
                QMessageBox.StandardButton.Cancel,
                QMessageBox.StandardButton.Ok,
            )
            if result == QMessageBox.StandardButton.Cancel:
                self.icon_path_line.clear()
            elif result == QMessageBox.StandardButton.Ok:
                self.icon_file_dlg.exec()

    @Slot(bool)
    def handle_ready_to_pack(self, ready: bool):
        self.run_packaging_btn.setEnabled(ready)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Py2ExeWidget(None)
    window.show()
    sys.exit(app.exec())
