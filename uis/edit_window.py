# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["MultiItemEditWindow", "MultiPkgEditWindow"]

import sys
from typing import Optional

from PySide6.QtCore import Slot, Qt, Signal
from PySide6.QtWidgets import QWidget, QListWidget, QPushButton, QVBoxLayout, QHBoxLayout, QListWidgetItem, QApplication

from uis.dialog import PkgBrowserDlg


# MultiItemEditWindow 窗口，添加多个条目 --hidden-import
class MultiItemEditWindow(QWidget):
    items_selected = Signal(list)

    def __init__(self, parent=None):
        super(MultiItemEditWindow, self).__init__(parent)

        self.item_list_widget = QListWidget()

        self.new_btn = QPushButton()
        self.delete_btn = QPushButton()

        self.ok_btn = QPushButton()
        self.cancel_btn = QPushButton()

        self.btn_layout = QVBoxLayout()

        self._setup_ui()
        self._setup_layout()
        self._conn_slots()

    def _setup_ui(self):
        self.new_btn.setText("New")
        self.delete_btn.setText("Delete")

        self.ok_btn.setText("Ok")
        self.cancel_btn.setText("Cancel")

    def _setup_layout(self):
        self.btn_layout.addWidget(self.new_btn)
        self.btn_layout.addWidget(self.delete_btn)
        self.btn_layout.addStretch(10)

        upper_layout = QHBoxLayout()
        upper_layout.addWidget(self.item_list_widget)
        upper_layout.addLayout(self.btn_layout)

        lower_layout = QHBoxLayout()
        lower_layout.addStretch(10)
        lower_layout.addWidget(self.ok_btn)
        lower_layout.addWidget(self.cancel_btn)

        main_layout = QVBoxLayout()
        main_layout.addLayout(upper_layout)
        main_layout.addLayout(lower_layout)

        self.setLayout(main_layout)

    def _conn_slots(self):
        @Slot()
        def handle_new_btn():
            new_item = QListWidgetItem()
            new_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsEditable)
            self.item_list_widget.addItem(new_item)
            self.item_list_widget.editItem(new_item)

        @Slot()
        def handle_delete_btn():
            self.item_list_widget.takeItem(self.item_list_widget.currentRow())

        @Slot()
        def handle_ok_btn():
            self.items_selected.emit(self._submit())
            self.close()

        self.new_btn.clicked.connect(handle_new_btn)
        self.delete_btn.clicked.connect(handle_delete_btn)

        self.ok_btn.clicked.connect(handle_ok_btn)
        self.cancel_btn.clicked.connect(self.close)

    def _submit(self) -> list[str]:
        item_list = []

        for row in range(self.item_list_widget.count()):
            item_text = self.item_list_widget.item(row).text()
            if item_text == "":
                self.item_list_widget.takeItem(row)
            else:
                item_list.append(item_text)

        return item_list

    def load_items(self, items: list[str]) -> None:
        self.item_list_widget.clear()

        for item in items:
            list_widget_item = QListWidgetItem(item)
            list_widget_item.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable | Qt.ItemFlag.ItemIsEditable)
            self.item_list_widget.addItem(list_widget_item)


# MultiPkgEditWindow 窗口，新增 python 模块
class MultiPkgEditWindow(MultiItemEditWindow):
    def __init__(self, pkg_browser_dlg: PkgBrowserDlg, parent: Optional[QWidget] = None) -> None:
        self.browser_pkg_btn = QPushButton()
        self.pkg_browser_dlg = pkg_browser_dlg
        super(MultiPkgEditWindow, self).__init__(parent)

    def _setup_ui(self):
        super()._setup_ui()
        self.browser_pkg_btn.setText("Browse Packages")

    def _setup_layout(self):
        super()._setup_layout()
        self.btn_layout.insertWidget(2, self.browser_pkg_btn)

    def _conn_slots(self):
        super()._conn_slots()
        self.browser_pkg_btn.clicked.connect(self.pkg_browser_dlg.exec)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MultiItemEditWindow()
    window.show()
    sys.exit(app.exec())
