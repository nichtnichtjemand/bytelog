from . import formatter, records


class Logger:
    def __init__(self, name: str, loglevel: str = "DEBUG"):
        self.name = name
        self.loglevel = loglevel

    def debug(self, message: str):
        log = records.LogRecord("log", "DEBUG", message)
        self._log(log)

    def info(self, message: str):
        log = records.LogRecord("log", "INFO", message)
        self._log(log)

    def warn(self, message: str):
        log = records.LogRecord("log", "WARN", message)
        self._log(log)

    def error(self, message: str):
        log = records.LogRecord("log", "ERROR", message)
        self._log(log)

    def _log(self, log: records.LogRecord):
        print(formatter.format_log(log))
