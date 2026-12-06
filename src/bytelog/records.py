from datetime import datetime


class LogRecord:
    def __init__(self, name: str, loglevel: str, message: str):
        if not loglevel in ["DEBUG", "INFO", "WARNING", "ERROR"]:
            raise ValueError("Unknown loglevel")
        self.name = name
        self.loglevel = loglevel
        self.message = message
        self.timestamp = datetime.now()

    def get(self) -> list[str | datetime]:
        return [self.name, self.loglevel, self.message, self.timestamp]
