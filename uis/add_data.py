# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["AddDataWindow"]

import sys
from pathlib import Path

from PySide6.QtCore import Slot, Qt, QItemSelectionModel, Signal
from PySide6.QtWidgets import QWidget, QFileDialog, QPushButton, QApplication, QTableWidget, QHeaderView, QVBoxLayout, QHBoxLayout, QTableWidgetItem


# AddDataWindow 窗口, 用于支持 --add-data 和 --add-binary
class AddDataWindow(QWidget):
    data_item = tuple[Path, str]
    data_selected = Signal(list)

    def __init__(self, parent=None):
        super(AddDataWindow, self).__init__(parent)

        self._work_dir = Path(".").absolute()

        self.data_file_browser = QFileDialog(self)
        self.data_dir_browser = QFileDialog(self)
        self.data_item_table = QTableWidget(self)

        self.new_btn = QPushButton()
        self.browse_btn = QPushButton()
        self.browse_dir_btn = QPushButton()
        self.delete_btn = QPushButton()
        self.ok_btn = QPushButton()
        self.cancel_btn = QPushButton()

        self._setup_ui()
        self._setup_layout()
        self._conn_slots()

    def _setup_ui(self):
        self.setWindowTitle("add data/binary")
        self.setMinimumWidth(550)

        self.data_file_browser.setFileMode(QFileDialog.FileMode.ExistingFile)
        self.data_dir_browser.setFileMode(QFileDialog.FileMode.Directory)

        self.data_item_table.setColumnCount(2)
        self.data_item_table.setRowCount(0)
        self.data_item_table.setHorizontalHeaderLabels(["source", "target"])
        self.data_item_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.data_item_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)

        self.new_btn.setText("&New")
        self.browse_btn.setText("Browse &File")
        self.browse_dir_btn.setText("&Browse Folder")
        self.delete_btn.setText("&Delete")

        self.ok_btn.setText("&Ok")
        self.cancel_btn.setText("&Cancel")

    def _setup_layout(self):
        btn_layout = QVBoxLayout()
        btn_layout.addWidget(self.new_btn)
        btn_layout.addWidget(self.browse_btn)
        btn_layout.addWidget(self.browse_dir_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addStretch(5)

        upper_layout = QHBoxLayout()
        upper_layout.addWidget(self.data_item_table)
        upper_layout.addLayout(btn_layout)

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
            row_count = self.data_item_table.rowCount()
            source_item = QTableWidgetItem("")
            source_item.setFlags(
                Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable
            )
            self.data_item_table.setRowCount(row_count + 1)
            self.data_item_table.setItem(row_count, 0, source_item)
            self.data_item_table.setItem(row_count, 1, QTableWidgetItem("."))
            self.data_item_table.setCurrentCell(
                row_count, 0, QItemSelectionModel.SelectionFlag.Select
            )

        @Slot()
        def handle_delete_btn():
            self.data_item_table.removeRow(self.data_item_table.currentRow())

        @Slot()
        def handle_browse_btn():
            if (
                    self.data_item_table.currentRow() == -1
                    or self.data_item_table.currentColumn() == 1
            ):
                return

            self.data_file_browser.open()

        @Slot()
        def handle_browse_dir_btn():
            if (
                    self.data_item_table.currentRow() == -1
                    or self.data_item_table.currentColumn() == 1
            ):
                return
            self.data_dir_browser.open()

        @Slot(str)
        def handle_browse_selected(file_path: str):
            path = Path(file_path)
            current_row = self.data_item_table.currentRow()

            source_item = QTableWidgetItem(str(path.absolute()))
            source_item.setFlags(
                Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable
            )
            self.data_item_table.setItem(current_row, 0, source_item)

            if path.is_dir():
                try:
                    dest_item = QTableWidgetItem(str(path.relative_to(self._work_dir)))
                except ValueError:
                    dest_item = QTableWidgetItem(str(path.name))

                self.data_item_table.setItem(current_row, 1, dest_item)
            else:
                self.data_item_table.setItem(current_row, 1, QTableWidgetItem("."))

        @Slot()
        def handle_ok_btn():
            row = 0
            while row < self.data_item_table.rowCount():
                if self.data_item_table.item(row, 0).text() == "":
                    self.data_item_table.removeRow(row)
                else:
                    row += 1
            self.data_selected.emit(self._submit())
            self.close()

        self.new_btn.clicked.connect(handle_new_btn)
        self.delete_btn.clicked.connect(handle_delete_btn)
        self.browse_btn.clicked.connect(handle_browse_btn)
        self.browse_dir_btn.clicked.connect(handle_browse_dir_btn)
        self.data_file_browser.fileSelected.connect(handle_browse_selected)
        self.data_dir_browser.fileSelected.connect(handle_browse_selected)

        self.ok_btn.clicked.connect(handle_ok_btn)
        self.cancel_btn.clicked.connect(self.close)

    def _submit(self) -> list[data_item]:
        all_data_item_list = []
        for row in range(self.data_item_table.rowCount()):
            path = Path(self.data_item_table.item(row, 0).text())
            dest = self.data_item_table.item(row, 1).text()
            all_data_item_list.append((path, dest))

        return all_data_item_list

    def set_work_dir(self, work_dir: Path):
        self._work_dir = work_dir
        self.data_file_browser.setDirectory(work_dir.__str__())
        self.data_dir_browser.setDirectory(work_dir.__str__())

    def load_data_item_list(self, all_data_item_list: list[data_item]):
        self.data_item_table.setRowCount(len(all_data_item_list))
        for row, data_item in enumerate(all_data_item_list):
            source_item = QTableWidgetItem(str(data_item[0].absolute()))
            source_item.setFlags(
                Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable
            )
            self.data_item_table.setItem(row, 0, source_item)
            self.data_item_table.setItem(row, 1, QTableWidgetItem(data_item[1]))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = AddDataWindow()
    window.show()
    sys.exit(app.exec())
