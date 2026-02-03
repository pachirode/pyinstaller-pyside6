# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["PyEnv", "ALL_PY_ENVS"]

import json
import subprocess
from pathlib import Path
from typing import Optional

from constants.pyenv import PyEnvType
from utils.specific_funcs import get_sys_python


class PyEnv:
    def __init__(self, executable_path: str | Path, type_: Optional[PyEnvType] = PyEnvType.UNKNOWN) -> None:
        self.__exe_path = str(Path(executable_path).absolute())
        self.__py_version = None
        self.__installed_pkgs = None

        if type_ is None:
            # type_ 为 None 表示特殊含义“待推断”
            self.__type = self.infer_type(self.__exe_path)
        else:
            self.__type = type_

    def __repr__(self) -> str:
        return f"PyEnv object (executable_path={self.__exe_path}, type={self.__type})"

    @property
    def exe_path(self) -> str:
        """Python 可执行文件路径（实例属性，只读）"""

        return self.__exe_path

    @property
    def py_version(self) -> str:
        """Python 版本（实例属性，只读）"""

        if self.__py_version is None:
            self.__py_version = self.get_py_version(self.__exe_path)
        return self.__py_version

    @property
    def installed_packages(self) -> list[dict]:
        """已安装的包列表（实例属性，只读）

        对于每个 PyEnv 实例，首次访问此属性耗时会很长

        :return: 包列表，形如 [{'name': 'aiohttp', 'version': '3.9.1'}, {'name': 'aiosignal', 'version': '1.3.1'}, ...]
        """

        if self.__installed_pkgs is None:
            self.__installed_pkgs = self.get_installed_packages(self.__exe_path)
        return self.__installed_pkgs

    @property
    def type(self) -> PyEnvType:
        """Python 解释器类型（实例属性，只读）"""

        return self.__type

    @staticmethod
    def get_py_version(executable_path: str | Path) -> str:
        """获取Python解释器的版本，以形如 "3.11.7" 的字符串形式返回

        由于需要运行子进程，此函数耗时较长，应尽量减少调用次数

        :param executable_path: Python 可执行文件路径
        :return: Version of the Python interpreter, such as "3.11.7".
        """

        cmd = [
            f"{executable_path}",
            "-c",
            "import platform;print(platform.python_version(), end='')",
        ]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            version = result.stdout
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"Failed to get Python version: {e.output}") from e
        return version

    @staticmethod
    def get_installed_packages(executable_path: str | Path) -> list[dict]:
        """获取该 Python 环境中已安装的包信息

        由于需要运行子进程与解析json，此函数耗时极长，应尽量减少调用次数

        :param executable_path: Python 解释器可执行文件路径
        :return: 包列表，形如 [{'name': 'aiohttp', 'version': '3.9.1'}, {'name': 'aiosignal', 'version': '1.3.1'}, ...]
        """

        cmd = [
            f"{executable_path}",
            "-m",
            "pip",
            "list",
            "--format",
            "json",
            "--disable-pip-version-check",
            "--no-color",
            "--no-python-version-warning",
        ]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            pip_list = result.stdout
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"Failed to get installed packages: {e.output}") from e
        except Exception as e:
            raise RuntimeError(f"An error occurred: {e}") from e

        try:
            installed_packages: list[dict] = json.loads(pip_list)
        except json.decoder.JSONDecodeError as e:
            raise RuntimeError(f"Failed to parse installed packages: {e}") from e

        return installed_packages

    @staticmethod
    def infer_type(executable_path: str | Path) -> PyEnvType:
        """推断 Python 环境类型，如 system venv Poetry Conda 等

        暂时仅通过解析解释器绝对路径，字符串正则匹配来判断，有待改进

        :param executable_path: Python 可执行文件路径
        :return: PyEnvType 枚举类的成员
        """

        # 确保路径为 POSIX 风格的绝对路径
        exe_path = Path(executable_path).absolute().as_posix()

        # # 使用正则表达式匹配来检测不同的环境类型
        # TODO 使用 pyparsing 解析
        # regexes = [
        #     (r"^.*venv.*", PyEnvType.venv),
        #     (r"^.*pypoetry.*", PyEnvType.poetry),
        #     (r"^.*conda.*", PyEnvType.conda),
        #     (
        #         re.escape(f"{Path(get_sys_python()).absolute().as_posix()}"),
        #         PyEnvType.system
        #     )]
        # for regex, env_type in regexes:
        #     match = re.search(regex, str(__exe_path))
        #     if match:
        #         return env_type

        # 简单的字符串 in 方法，效率应该远高于正则匹配
        match_pair = [
            ("venv", PyEnvType.VENV),
            ("pypoetry", PyEnvType.POETRY),
            ("conda", PyEnvType.CONDA),
            (f"{Path(get_sys_python()).absolute().as_posix()}", PyEnvType.SYSTEM),
        ]

        for patten, env_type in match_pair:
            if patten in exe_path:
                return env_type

        return PyEnvType.UNKNOWN

    def pkg_installed(self, package_name: str) -> bool:
        """检查特定软件包是否已安装

        :param package_name: 待检索的软件包名称
        :return: 是否已安装
        """

        return any(pkg["name"] == package_name for pkg in self.installed_packages)

    def install_package(self, package_name: str) -> int:
        """安装特定软件包

        :param package_name: 待安装的软件包名称
        :return: pip install 命令返回值
        :raise RuntimeError: pip install 错误
        """

        cmd = [
            self.__exe_path,
            "-m",
            "pip",
            "install",
            "--upgrade",
            package_name,
        ]

        try:
            # 运行 pip install 命令，安装指定模块
            result = subprocess.run(cmd, capture_output=True, text=True)
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"Failed to install package: {e.output}") from e
        except Exception as e:
            raise RuntimeError(f"An error occurred: {e}") from e
        else:
            return result.returncode


ALL_PY_ENVS: list[PyEnv] = []
