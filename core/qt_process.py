# Original code Copyright (C) 2022 muziing
# Modifications Copyright (C) 2026 pachirode
#
# Licensed under the GPLv3 License: https://www.gnu.org/licenses/gpl-3.0.html
#
# For details: https://github.com/muziing/Py2exe-GUI/blob/main/README.md#license

__all__ = ["SubProcessOutputType", "QtSubProcessTool"]

from enum import IntEnum, auto
from pathlib import Path
from typing import Optional
from warnings import warn

from PySide6.QtCore import QObject, Signal, QProcess, QIODeviceBase, QUrl
from PySide6.QtGui import QDesktopServices

from core.qt_file import qba_to_str


def open_url(url: str) -> None:
    QDesktopServices.openUrl(QUrl(url))


class SubProcessOutputType(IntEnum):
    STATE = auto()
    STDOUT = auto()
    STDERR = auto()
    STARTED = auto()
    FINISHED = auto()
    ERROR = auto()


class QtSubProcessTool(QObject):
    output = Signal(str)

    def __init__(self, program, parent=None, arguments=(), work_dir="./"):
        super(QtSubProcessTool, self).__init__(parent)

        self.program = program
        self._arguments = arguments
        self._work_dir = work_dir
        self._process: Optional[QProcess] = None
        self.exit_code = 0
        self.exit_status: QProcess.ExitStatus = QProcess.ExitStatus.NormalExit

    def _conn_slots(self):
        self._process.stateChanged.connect(self._handle_state)
        self._process.readyReadStandardOutput.connect(self._handle_stdout)
        self._process.readyReadStandardError.connect(self._handle_stderr)
        self._process.started.connect(self._process_started)
        self._process.finished.connect(self._process_finished)
        self._process.errorOccurred.connect(self._handle_error)

    def _process_started(self):
        self.output.emit((SubProcessOutputType.STARTED, "started"))

    def _process_finished(self, code, status: QProcess.ExitStatus):
        self.exit_code = code
        self.exit_status = status
        self.output.emit((SubProcessOutputType.FINISHED, str(code)))
        self._process = None

    def _handle_stdout(self):
        if self._process:
            data = self._process.readAllStandardOutput()
            stdout = qba_to_str(data)
            self.output.emit((SubProcessOutputType.STDOUT, stdout))

    def _handle_stderr(self):
        if self._process:
            data = self._process.readAllStandardError()
            stderr = qba_to_str(data)
            self.output.emit((SubProcessOutputType.STDERR, stderr))

    def _handle_state(self, state: QProcess.ProcessState):
        states = {
            QProcess.ProcessState.NotRunning: "The process is not running.",
            QProcess.ProcessState.Starting: "The process is starting...",
            QProcess.ProcessState.Running: "The process is running...",
        }
        state_name = states[state]
        self.output.emit((SubProcessOutputType.STATE, state_name))

    def _handle_error(self, error: QProcess.ProcessError):
        process_error = {
            QProcess.ProcessError.FailedToStart: "The process failed to start.",
            QProcess.ProcessError.Crashed: "The process has crashed.",
            QProcess.ProcessError.Timedout: "The process has timed out.",
            QProcess.ProcessError.WriteError: "A write error occurred in the process.",
            QProcess.ProcessError.ReadError: "A read error occurred in the process",
            QProcess.ProcessError.UnknownError: "An unknown error has occurred in the process.",
        }
        error_type = process_error[error]

        if self._process:
            self.abort_process(0)
        self.output.emit((SubProcessOutputType.ERROR, error_type))
        warn(error_type, category=RuntimeWarning, stacklevel=3)
        self._process = None

    def start_process(self, *, mode: QIODeviceBase.OpenModeFlag = QIODeviceBase.OpenModeFlag.ReadWrite, timeout=1000):
        if self._process is None:
            self._process = QProcess(self)
            self._conn_slots()
            self._process.setWorkingDirectory(self._work_dir)
            self._process.start(self.program, self._arguments, mode)
            return self._process.waitForStarted(timeout)
        return False

    def abort_process(self, timeout=5000):
        if self._process:
            self._process.terminate()
            is_finished = self._process.waitForFinished(
                timeout
            )
            if not is_finished:
                self._process.kill()
            return is_finished
        else:
            return True

    def set_program(self, program):
        self.program = program

    def set_arguments(self, arguments):
        self._arguments = arguments

    def set_work_dir(self, work_dir):
        work_dir = Path(work_dir)
        if work_dir.is_dir():
            self._work_dir = work_dir.__str__()
            return True
        return False
