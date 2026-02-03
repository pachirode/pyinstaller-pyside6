# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["ScriptFileDlg", "IconFileDlg", "InterpreterFileDlg", "PkgBrowserDlg", "SubProcessDlg"]

import sys

from PySide6.QtCore import Slot
from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import QFileDialog, QApplication, QTableWidget, QHeaderView, QVBoxLayout, QDialog, QTableWidgetItem, QLabel, QTextBrowser, QPushButton

from constants.runtime_info import RUNTIME_INFO, Platform
from core.qt_process import SubProcessOutputType


# BaseDlg 文本对话框自定义基类
class BaseDlg(QFileDialog):
    def __init__(self, parent=None):
        super(BaseDlg, self).__init__(parent)

        self.setAcceptMode(QFileDialog.AcceptMode.AcceptOpen)
        self.setViewMode(QFileDialog.ViewMode.Detail)
        self.setFileMode(QFileDialog.FileMode.ExistingFile)
        self.setLabelText(QFileDialog.DialogLabel.Accept, "Open")
        self.setLabelText(QFileDialog.DialogLabel.Reject, "Cancel")


# ScriptFileDlg 文件对话框，获取入口文件
class ScriptFileDlg(BaseDlg):
    def __init__(self, parent=None):
        super(ScriptFileDlg, self).__init__(parent)

        self.setNameFilters(
            (
                "Python Script (*.py *.pyw)",
                "All Files (*)",
            )
        )
        self.setLabelText(QFileDialog.DialogLabel.FileName, "Python Entry File")
        self.setLabelText(QFileDialog.DialogLabel.FileType, "Python File")


# IconFileDlg 文件对话框，获取图标
class IconFileDlg(BaseDlg):

    def __init__(self, parent=None) -> None:
        super(IconFileDlg, self).__init__(parent)

        self.setNameFilters(
            (
                "Icon Files (*.ico *.icns)",
                "All Files (*)",
            )
        )
        self.setLabelText(QFileDialog.DialogLabel.FileName, "App Icon")
        self.setLabelText(QFileDialog.DialogLabel.FileType, "Icon File")


# InterpreterFileDlg 文件对话框，获取 python 解释器
class InterpreterFileDlg(BaseDlg):
    def __init__(self, parent=None) -> None:
        super(InterpreterFileDlg, self).__init__(parent)

        self.setLabelText(QFileDialog.DialogLabel.FileName, "Python Interpreter")
        self.setLabelText(QFileDialog.DialogLabel.FileType, "Executable File")

        if RUNTIME_INFO.platform == Platform.WINDOWS:
            self.setNameFilters(
                (
                    "Python Interpreter (python.exe)",
                    "Executable Files (*.exe)",
                    "All Files (*)",
                )
            )
        else:
            self.setNameFilters(
                (
                    "Python Interpreter (python3*)",
                    "All Files (*)",
                )
            )


# PkgBrowserDlg 文件对话框，获取 python 第三方库
class PkgBrowserDlg(QDialog):
    def __init__(self, parent=None) -> None:
        super(PkgBrowserDlg, self).__init__(parent)

        self.pkg_list: list[tuple[str, str]] = []
        self.pkg_table = QTableWidget()

        self._setup_ui()
        self._setup_layout()

    def _setup_ui(self):
        self.setWindowTitle("Install python package")

        self.pkg_table.setColumnCount(2)
        self.pkg_table.setHorizontalHeaderLabels(["Name", "Version"])
        self.pkg_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.pkg_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)

    def _setup_layout(self):
        main_layout = QVBoxLayout()
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(self.pkg_table)

        self.setLayout(main_layout)

    def load_pkg_list(self, pkg_list: list[dict[str, str]]) -> None:
        package_lists = []

        for pkg in pkg_list:
            pkg_name = pkg["name"]
            pkg_version = pkg["version"]
            package_lists.append((pkg_name, pkg_version))
        self.pkg_list = package_lists
        self._pkg_table_update()

    def _pkg_table_update(self) -> None:
        self.pkg_table.setRowCount(len(self.pkg_list))
        for row, pkg in enumerate(self.pkg_list):
            self.pkg_table.setItem(row, 0, QTableWidgetItem(pkg[0]))
            self.pkg_table.setItem(row, 1, QTableWidgetItem(pkg[1]))


class SubProcessDlg(QDialog):
    def __init__(self, parent=None) -> None:
        super(SubProcessDlg, self).__init__(parent)

        self.info_label = QLabel()
        self.text_browser = QTextBrowser()

        self.multi_btn = QPushButton()

        self._setup_ui()
        self._setup_layout()

    def _setup_ui(self):
        self.setMinimumSize(500, 400)
        self.setModal(True)

    def _setup_layout(self):
        main_layout = QVBoxLayout()
        main_layout.addWidget(self.info_label)
        main_layout.addWidget(self.text_browser)
        main_layout.addWidget(self.multi_btn)

        self.setLayout(main_layout)

    @Slot(tuple)
    def handle_output(self, subprocess_output: tuple[SubProcessOutputType, str]) -> None:
        output_type, output_text = subprocess_output

        if output_type == SubProcessOutputType.STATE:
            self.info_label.setText(output_text)
            if output_text == "The process is running":
                self.multi_btn.setText("Cancel")
        elif (
                output_type == SubProcessOutputType.STDOUT
                or output_type == SubProcessOutputType.STDERR
        ):
            self.text_browser.append(output_text)
        elif output_type == SubProcessOutputType.FINISHED:
            if output_text == "0":
                self.info_label.setText("Done")
                self.multi_btn.setText("Open Dist")
            else:
                self.info_label.setText(f"Execution ends, an error occurs and exit code is {output_text}")
                self.multi_btn.setText("Cancel")
        elif output_type == SubProcessOutputType.ERROR:
            self.info_label.setText("Execution Error!")
            self.text_browser.append(f"Subprocess output: {output_text}")
            self.multi_btn.setText("Close")
        elif not isinstance(output_type, SubProcessOutputType):
            raise ValueError(f"Unsupported output type: {output_type}")

    def closeEvent(self, event: QCloseEvent) -> None:
        self.finished.emit(-1)
        self.text_browser.clear()
        super().closeEvent(event)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    # window = ScriptFileDlg()
    # window = PkgBrowserDlg()
    window = SubProcessDlg()
    window.show()
    sys.exit(app.exec())
