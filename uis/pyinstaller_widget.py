# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["PyinstallerOptionTable"]

import sys
import warnings

import yaml
from PySide6.QtWidgets import QTableWidget, QApplication, QHeaderView, QTableWidgetItem

from constants.runtime_info import RUNTIME_INFO
from core.qt_file import QtFileOpen


def load_pyinst_options() -> dict[str, str]:
    """从数据文件中读取并解析 PyInstaller 命令选项信息，按运行时平台筛选后返回

    若加载失败，则抛出警告、返回空字典
    由于涉及QRC资源文件读取与遍历，耗时稍长，应尽量减少此函数调用次数

    :return: 选项信息字典，{option: description}
    """

    try:
        with QtFileOpen(":/Configs/pyinstaller_config", encoding="utf-8") as option_file:
            option_file_text = option_file.read()
    except OSError as e:
        warnings.warn(
            f"Failed to load PyInstaller Options: {e}", RuntimeWarning, stacklevel=1
        )
        return dict()

    try:
        # 优先使用性能更高的 CLoader 进行解析
        opt_data = yaml.load(option_file_text, Loader=yaml.CLoader)
    except AttributeError:
        # 如果没有可用的 C 扩展，则使用纯 Python 解析
        # https://pyyaml.org/wiki/PyYAMLDocumentation
        opt_data = yaml.load(option_file_text, Loader=yaml.Loader)

    option_dict = {
        option["option"]: option["description"]
        for option in opt_data["options"]
        if (
                option["platform"] == ["all"]
                or RUNTIME_INFO.platform.value in option["platform"]
        )
    }

    return option_dict


class PyinstallerOptionTable(QTableWidget):
    def __init__(self, parent=None):
        super(PyinstallerOptionTable, self).__init__(parent)

        self.setWindowTitle("PyInstaller 命令选项")
        self.setMinimumSize(700, 430)

        self.option_dict = load_pyinst_options()

        self._setup_ui()

    def _setup_ui(self):
        self.setColumnCount(2)
        self.setHorizontalHeaderLabels(["Option", "Description"])
        self.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)

        self.setRowCount(len(self.option_dict))
        for index, (option, description) in enumerate(self.option_dict.items()):
            self.setItem(index, 0, QTableWidgetItem(option))
            self.setItem(index, 1, QTableWidgetItem(description))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = PyinstallerOptionTable()
    window.show()
    sys.exit(app.exec())
