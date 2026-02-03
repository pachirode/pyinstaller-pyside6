# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["ArgumentsBrowser"]

import sys

from PySide6.QtGui import QContextMenuEvent
from PySide6.QtWidgets import QTextBrowser, QMenu, QApplication


# ArgumentsBrowser 文本浏览器，用来展示命令行参数
class ArgumentsBrowser(QTextBrowser):
    def __init__(self, parent=None):
        super(ArgumentsBrowser, self).__init__(parent)

        self.context_menu = QMenu(self)
        copy_action = self.context_menu.addAction("Copy")
        copy_action.triggered.connect(self.copy)

    def contextMenuEvent(self, event: QContextMenuEvent):
        self.context_menu.exec(event.globalPos())

    def _handle_copy_action(self):
        self.selectAll()
        self.copy()

    def enrich_args_text(self, args_list):
        line_continuation = "\\" + "<br>" + ("&nbsp;" * 4)

        enriched_args_list = [args_list[0]]

        for arg in args_list[1:]:
            if arg.startswith("-") or arg.startswith("--"):
                enriched_args_list.append(line_continuation)
            enriched_args_list.append(arg)

        self.setText("pyinstaller " + " ".join(enriched_args_list))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ArgumentsBrowser()
    window.show()
    sys.exit(app.exec())
