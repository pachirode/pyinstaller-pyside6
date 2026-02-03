# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = [
    "open_dir_in_explorer",
    "get_sys_python",
    "get_user_config_dir",
    "get_user_cache_dir",
    "get_venv_python",
]

import subprocess
import warnings
from pathlib import Path

from constants.runtime_info import RUNTIME_INFO, Platform


def open_dir_in_explorer(dir_path: str | Path):
    try:
        if RUNTIME_INFO.platform == Platform.WINDOWS:
            import os  # fmt: skip
            os.startfile(dir_path)  # type: ignore
        elif RUNTIME_INFO.platform == Platform.LINUX:
            subprocess.call(["xdg-open", dir_path])
        elif RUNTIME_INFO.platform == Platform.MACOS:
            subprocess.call(["open", dir_path])
        else:
            raise RuntimeError("Current OS is not supported.")
    except OSError as e:
        warnings.warn(
            f"Error occurred while trying to open directory in explorer: {e}",
            RuntimeWarning,
            stacklevel=2,
        )


def get_sys_python() -> str:
    """获取系统默认 Python 解释器的可执行文件位置

    :return: Python 可执行文件路径
    :raise RuntimeError: 当前操作系统不受支持时抛出
    :raise FileNotFoundError: 未找到 Python 解释器抛出
    """

    if RUNTIME_INFO.platform == Platform.WINDOWS:
        cmd = ["powershell.exe", "(Get-Command python).Path"]  # PowerShell
    elif RUNTIME_INFO.platform in (Platform.LINUX, Platform.MACOS):
        cmd = ["which", "python3"]
    else:
        raise RuntimeError("Current OS is not supported.")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        python_path = result.stdout.strip()
    except subprocess.CalledProcessError as e:
        warnings.warn(
            f"Error occurred while trying to get system default Python interpreter: {e.output}",
            RuntimeWarning,
            stacklevel=2,
        )
        raise

    if not Path(python_path).exists():
        raise FileNotFoundError(f"Python interpreter not found: {python_path}")

    return python_path


def get_user_config_dir() -> Path:
    """获取当前平台用户配置文件目录路径

    :return: 用户配置文件目录路径
    :raise RuntimeError: 当前操作系统不受支持时抛出
    """

    if RUNTIME_INFO.platform == Platform.WINDOWS:
        return Path.home() / "AppData" / "Roaming"
    elif RUNTIME_INFO.platform == Platform.LINUX:
        return Path.home() / ".config"
    elif RUNTIME_INFO.platform == Platform.MACOS:
        return Path.home() / "Library" / "Application Support"
    else:
        raise RuntimeError("Current OS is not supported.")


def get_user_cache_dir() -> Path:
    """获取当前平台用户缓存或数据文件目录路径

    :return: 用户缓存目录路径
    :raise RuntimeError: 当前操作系统不受支持时抛出
    """

    if RUNTIME_INFO.platform == Platform.WINDOWS:
        return Path.home() / "AppData" / "Local"
    elif RUNTIME_INFO.platform == Platform.LINUX:
        return Path.home() / ".cache"
    elif RUNTIME_INFO.platform == Platform.MACOS:
        return Path.home() / "Library" / "Caches"
    else:
        raise RuntimeError("Current OS is not supported.")


def get_venv_python(root_path: str | Path) -> Path:
    """获取当前平台 venv 虚拟环境中 Python 解释器的可执行文件位置

    :param root_path: venv 虚拟环境根路径
    :return: Python 可执行文件路径
    :raise RuntimeError: 当前操作系统不受支持时抛出
    """

    root = Path(root_path)

    if RUNTIME_INFO.platform == Platform.WINDOWS:
        return root / "Scripts" / "python.exe"
    elif RUNTIME_INFO.platform in (Platform.LINUX, Platform.MACOS):
        return root / "bin" / "python3"
    else:
        raise RuntimeError("Current OS is not supported.")
