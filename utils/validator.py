# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["FilePathValidator", "InterpreterValidator"]

import os
import subprocess
import warnings
from importlib import util as importlib_util
from pathlib import Path

from constants.runtime_info import RUNTIME_INFO, Platform


class FilePathValidator:

    @classmethod
    def validate_script(cls, script_path: str | Path) -> bool:
        path = Path(script_path)
        return path.exists() and path.is_file() and os.access(script_path, os.R_OK)

    @classmethod
    def validate_icon(cls, icon_path: str | Path) -> bool:
        path = Path(icon_path)

        if not (path.exists() and path.is_file() and os.access(icon_path, os.R_OK)):
            return False

        if importlib_util.find_spec("PIL") is not None:
            # 如果安装了可选依赖 Pillow，则进行更精确的判断
            from PIL import Image, UnidentifiedImageError

            try:
                with Image.open(path) as img:
                    img_format: str = img.format
            except UnidentifiedImageError:
                return False
            else:
                if img_format is None:
                    return False
                elif RUNTIME_INFO.platform == Platform.WINDOWS:
                    return img_format == "ICO"
                elif RUNTIME_INFO.platform == Platform.MACOS:
                    return img_format == "ICNS"

        else:
            # 若未安装 Pillow，则简单地用文件扩展名判断
            if RUNTIME_INFO.platform == Platform.WINDOWS:
                return path.suffix == ".ico"
            elif RUNTIME_INFO.platform == Platform.MACOS:
                return path.suffix == ".icns"

        return True


class InterpreterValidator:
    @classmethod
    def validate(cls, interpreter_path: str | Path | os.PathLike[str]):
        path = Path(interpreter_path).absolute()

        if not (path.exists() and path.is_file() and os.access(path, os.X_OK)):
            return False

        subprocess_args = [str(path), "-c", "import sys"]
        try:
            subprocess.run(args=subprocess_args, check=True)
        except subprocess.SubprocessError:
            return False
        except OSError as e:
            warnings.warn(
                f"Failed to start the Python interpreter validation subprocess for {path}: {e}",
                Warning,
                stacklevel=2,
            )
            return False
        else:
            return True
