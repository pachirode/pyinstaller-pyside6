# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["PackagingTask", "Packaging"]

from pathlib import Path
from typing import Optional, Any

from PySide6 import QtCore
from PySide6.QtCore import QObject, Slot, Signal

from constants.packaging import PackagingOpt
from core.qt_process import QtSubProcessTool
from utils.python_env import PyEnv
from utils.validator import FilePathValidator


# PackagingTask 打包任务类，处理用户输入
class PackagingTask(QObject):
    # option_set 实际类型为 tuple[PackagingOpt, Any]，设置为打包选项
    option_set = QtCore.Signal(tuple)
    option_error = QtCore.Signal(PackagingOpt)
    ready_to_pack = QtCore.Signal(bool)

    def __init__(self, parent: Optional[QObject] = None):
        super().__init__(parent)

        self.pyenv: Optional[PyEnv] = None
        self.using_option: dict[PackagingOpt, Any] = {val: None for val in PackagingOpt}

    @Slot(tuple)
    def on_opt_selected(self, option: tuple[PackagingOpt, Any]):
        arg_key, arg_value = option

        if arg_key == PackagingOpt.SCRIPTS_PATH:
            script_path = Path(arg_value)
            if FilePathValidator.validate_script(script_path):
                self.using_option[PackagingOpt.SCRIPTS_PATH] = script_path
                self.ready_to_pack.emit(True)
                self.option_set.emit(option)
                # 输出名默认与脚本名相同
                self.using_option[PackagingOpt.OUT_NAME] = script_path.stem
                self.option_set.emit((PackagingOpt.OUT_NAME, script_path.stem))
            else:
                self.ready_to_pack.emit(False)
                self.option_error.emit(arg_key)

        elif arg_key == PackagingOpt.ICON_PATH:
            icon_path = Path(arg_value)
            if FilePathValidator.validate_icon(icon_path):
                self.using_option[PackagingOpt.ICON_PATH] = icon_path
                self.option_set.emit(option)
            else:
                self.option_error.emit(arg_key)
        elif isinstance(arg_key, PackagingOpt):
            self.using_option[arg_key] = arg_value
            self.option_set.emit(option)
        else:
            raise TypeError(f"'{arg_key}' is not a instance of PackagingOpt.")


# Packaging 实际执行打包
class Packaging(QObject):
    args_settled = Signal(list)

    def __init__(self, parent: Optional[QObject] = None):
        super().__init__(parent)

        self.args_dict: dict = dict.fromkeys(PackagingOpt, "")
        self._args: list[str] = []
        self.subprocess: QtSubProcessTool = QtSubProcessTool("", parent=self)

    @Slot(tuple)
    def set_pyinstaller_args(self, arg: tuple[PackagingOpt, str]):
        arg_key, arg_value = arg
        if isinstance(arg_key, PackagingOpt):
            self.args_dict[arg_key] = arg_value
            self._add_pyinstaller_args()
            self._set_subprocess_working_dir()

    def _add_pyinstaller_args(self) -> None:
        """将命令参数字典中的参数按顺序添加到PyInstaller命令参数列表中"""

        self._args = []  # 避免重复添加

        self._args.append(self.args_dict[PackagingOpt.script_path])

        if self.args_dict[PackagingOpt.icon_path]:
            self._args.extend(["--icon", self.args_dict[PackagingOpt.icon_path]])

        if self.args_dict[PackagingOpt.add_data]:
            for item in self.args_dict[PackagingOpt.add_data]:
                self._args.extend(["--add-data", f"{item[0]}:{item[1]}"])

        if self.args_dict[PackagingOpt.add_binary]:
            for item in self.args_dict[PackagingOpt.add_binary]:
                self._args.extend(["--add-binary", f"{item[0]}:{item[1]}"])

        if self.args_dict[PackagingOpt.FD]:
            self._args.append(self.args_dict[PackagingOpt.FD])

        if self.args_dict[PackagingOpt.console]:
            self._args.append(self.args_dict[PackagingOpt.console])

        if self.args_dict[PackagingOpt.hidden_import]:
            for item in self.args_dict[PackagingOpt.hidden_import]:
                self._args.extend(["--hidden-import", item])

        if self.args_dict[PackagingOpt.out_name]:
            self._args.extend(["--name", self.args_dict[PackagingOpt.out_name]])

        if self.args_dict[PackagingOpt.clean]:
            self._args.append(self.args_dict[PackagingOpt.clean])

        self.args_settled.emit(self._args)

    def _set_subprocess_working_dir(self) -> None:
        """设置子进程工作目录"""

        script_path = self.args_dict[PackagingOpt.script_path]
        self.subprocess.set_work_dir(str(Path(script_path).parent))

    def set_python_path(self, python_path: str) -> None:
        self.subprocess.set_program(python_path)

    def run_packaging_process(self) -> None:
        # 从 Python 内启动 Pyinstaller，
        # 参见 https://pyinstaller.org/en/stable/usage.html#running-pyinstaller-from-python-code
        cmd = [
            "-c",
            f"import PyInstaller.__main__;PyInstaller.__main__.run({self._args})",
        ]

        self.subprocess.set_arguments(cmd)
        self.subprocess.start_process(
            mode=QtCore.QIODeviceBase.OpenModeFlag.ReadOnly, timeout=500
        )
