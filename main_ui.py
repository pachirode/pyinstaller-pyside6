# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

import sys

from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QMainWindow, QApplication, QStatusBar, QMenuBar, QTabWidget

from core.qt_packaging import PackagingTask, Packaging
from core.qt_process import open_url
from uis.dialog import SubProcessDlg
from uis.py2exe import Py2ExeWidget


class PackUnpackWidget(QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.central_widget = QTabWidget(self)
        self.packing_center_widget = Py2ExeWidget(self)

        self.menu_bar = QMenuBar(self)
        self.statusbar = QStatusBar(self)

        self.packaging_task = PackagingTask(self)
        self.packager = Packaging(self)
        self.subprocess_dlg = SubProcessDlg(self)

        self._setup_ui()

    def _setup_ui(self):
        self.setWindowTitle("Packing / Unpacking")
        self.resize(QGuiApplication.primaryScreen().availableSize() * 3 / 5)

        self.setCentralWidget(self.central_widget)
        self.central_widget.addTab(self.packing_center_widget, "Pyinstaller 打包")

        self.setMenuBar(self.menu_bar)
        self.statusbar.showMessage("Ready")
        self.setStatusBar(self.statusbar)

        self._setup_menu()

    def _setup_menu(self):
        file_menu = self.menu_bar.addMenu("&File")
        file_menu.addAction("Exit", self.close)

        help_menu = self.menu_bar.addMenu("&Help")

        help_menu.addAction("PyInstaller Documentation", lambda: open_url("https://pyinstaller.org/"))
        help_menu.addAction("PyInstaller Options Details", self.packing_center_widget.pyinstaller_option_table.show)
        help_menu.addSeparator()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = PackUnpackWidget()
    window.show()
    sys.exit(app.exec())
