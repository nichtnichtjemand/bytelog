import os
import sys
from pathlib import Path
from typing import Any

from . import config, formatter, records

loglevels = {"DEBUG": 10, "INFO": 20, "WARNING": 30, "ERROR": 40}


class Logger:
    def __init__(
        self,
        name: str,
        loglevel: str = "DEBUG",
        config_path: str | Path = config.cwd,
        config_file_name: str | Path = "pyproject.toml",
        log_to_file: bool = False,
        theme: str = "main",
    ):
        self.name = name
        self.loglevel = loglevel
        self.theme = theme
        config.set_path(config_path, config_file_name)
        config.set_key("write-file", log_to_file)

    def debug(self, message: str):
        log = records.LogRecord(self.name, "DEBUG", message)
        self._log(log)

    def info(self, message: str):
        log = records.LogRecord(self.name, "INFO", message)
        self._log(log)

    def warning(self, message: str):
        log = records.LogRecord(self.name, "WARNING", message)
        self._log(log)

    def error(self, message: str):
        log = records.LogRecord(self.name, "ERROR", message)
        self._log(log)

    def _log(self, log: records.LogRecord):
        loglevel = loglevels[self.loglevel]
        if loglevels[log.loglevel] < loglevel:
            return

        caller = self._find_caller()
        print(formatter.format_log(log, theme=self.theme, caller=caller))
        if config.get_key("write-file") == True:
            self._write_in_file(log)

    def _write_in_file(self, log: records.LogRecord):
        path = config.cwd / config.get_key("logging-file-path")
        caller = self._find_caller()

        with open(file=path, mode="a", encoding="utf-8") as file:
            file.write(
                f"{formatter.format_log(log, use_colors=False, theme=self.theme, caller=caller)}\n"
            )

    def set_config_file(
        self, path: str | Path | None = None, filename: str | Path | None = None
    ):
        if path != None and filename != None:
            config.set_path(path_value=path, config_file_name=filename)
        elif path != None and filename == None:
            config.set_path(path_value=path)
        elif path == None and filename != None:
            config.set_path(config_file_name=filename)
        else:
            raise ValueError("Neither path nor filename given")

    def set_key(self, name: str, value: Any):
        config.set_key(name, value)

    def _find_caller(self) -> tuple[str, str, str]:
        frame = sys._getframe(1)
        current_file = os.path.normcase(os.path.abspath(__file__))
        while frame:
            frame_file = os.path.normcase(os.path.abspath(frame.f_code.co_filename))

            if frame_file != current_file:
                filename = os.path.basename(frame.f_code.co_filename)
                lineno = str(frame.f_lineno)
                func_name = frame.f_code.co_name
                return (filename, lineno, func_name)

            frame = frame.f_back

        return ("unknown", "0", "unknown")
