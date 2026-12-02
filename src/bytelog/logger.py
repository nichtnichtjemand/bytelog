class Logger:
    def __init__(self, name: str, loglevel: str = "DEBUG"):
        self.name = name
        self.loglevel = loglevel

    def debug(self, message: str):
        self._log("DEBUG", message)

    def info(self, message: str):
        self._log("INFO", message)

    def warn(self, message: str):
        self._log("WARN", message)

    def error(self, message: str):
        self._log("ERROR", message)

    def _log(self, loglevel: str, message: str):
        print(f"[{loglevel}] {message}")
