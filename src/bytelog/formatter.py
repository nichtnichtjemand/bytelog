from . import records

colors = {
    "INFO": "\033[0m",
    "DEBUG": "\033[94m",
    "ERROR": "\033[91m",
    "WARNING": "\033[93m",
}


def format_log(record: records.LogRecord):
    color = colors[record.loglevel]
    formatted = f"[{color}{record.loglevel}\033[0m] \033[2m{record.timestamp.strftime('%H:%M:%S')} \033[0m{record.message}"
    return formatted
