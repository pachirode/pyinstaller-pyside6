# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["PackagingOpt"]

from enum import IntEnum, auto, unique


@unique
class PackagingOpt(IntEnum):
    SCRIPTS_PATH = auto()
    ICON_PATH = auto()
    FD = auto()
    CONSOLE = auto()
    OUT_NAME = auto()
    ADD_DATA = auto()
    ADD_BINARY = auto()
    HIDDEN_IMPORT = auto()
    CLEAN = auto()
