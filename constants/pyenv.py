# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

from enum import IntFlag, unique, auto


@unique
class PyEnvType(IntFlag):
    SYSTEM = auto()
    VENV = auto()
    POETRY = auto()  # POETRY 环境  HTTPS://PYTHON-POETRY.ORG/
    CONDA = auto()  # conda 环境  https://docs.conda.io/en/latest/
    UNKNOWN = auto()
