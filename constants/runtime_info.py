# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

import sys
from enum import StrEnum
from typing import NamedTuple


class Platform(StrEnum):
    WINDOWS = "Windows"
    LINUX = "Linux"
    MACOS = "macOS"
    UNKNOWN = "Unknown"


class RuntimeInfo(NamedTuple):
    platform: Platform
    is_bundled: bool


def get_platform() -> Platform:
    if sys.platform.startswith("win32"):
        return Platform.WINDOWS
    elif sys.platform.startswith("linux"):
        return Platform.LINUX
    elif sys.platform.startswith("darwin"):
        return Platform.MACOS
    else:
        return Platform.UNKNOWN


if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    is_bundled = True
else:
    is_bundled = False

RUNTIME_INFO = RuntimeInfo(get_platform(), is_bundled=is_bundled)
