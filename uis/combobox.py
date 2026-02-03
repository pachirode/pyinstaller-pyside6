# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["PyEnvComboBox"]

import sys

from PySide6.QtWidgets import QComboBox

from constants.pyenv import PyEnvType
from constants.runtime_info import RUNTIME_INFO
from utils.python_env import PyEnv, ALL_PY_ENVS
from utils.specific_funcs import get_sys_python


class PyEnvComboBox(QComboBox):
    def __init__(self, parent=None):
        super(PyEnvComboBox, self).__init__(parent)

        self._add_default_item()

    def _add_default_item(self):

        if not RUNTIME_INFO.is_bundled:
            default_pyenv = PyEnv(sys.executable, None)
        else:
            default_pyenv = PyEnv(get_sys_python(), PyEnvType.SYSTEM)

        ALL_PY_ENVS.append(default_pyenv)
        self.addItem(self.gen_item(default_pyenv), 0)

    @staticmethod
    def gen_item(pyenv: PyEnv):

        if not isinstance(pyenv.type, PyEnvType):
            raise ValueError(
                f'Current PyEnv type "{pyenv.type}" is not instance of "PyEnvType"'
            )

        version = pyenv.py_version

        text_map = {
            PyEnvType.SYSTEM: f"System [Python {version}]",
            PyEnvType.VENV: f"Venv [Python {version}]",
            PyEnvType.POETRY: f"Poetry [Python {version}]",
            PyEnvType.CONDA: f"Conda [Python {version}]",
            PyEnvType.UNKNOWN: f"Unknown [Python {version}]",
        }

        return text_map.get(pyenv.type, f"Unknown [Python {version}]")

    def get_current_pyenv(self) -> PyEnv:

        current_pyenv: PyEnv = ALL_PY_ENVS[self.currentData()]

        return current_pyenv
