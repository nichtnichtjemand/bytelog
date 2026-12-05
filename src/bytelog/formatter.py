from . import records

colors = {
    "INFO": "\033[0m",
    "DEBUG": "\033[94m",
    "ERROR": "\033[91m",
    "WARNING": "\033[93m",
    "GREY": "\033[2m",
    "NEUTRAL": "\033[0m",
}


def format_log(record: records.LogRecord, use_colors: bool = True) -> str:
    active_colors = colors if use_colors else {}

    level_color = active_colors.get(record.loglevel, "")
    neutral = active_colors.get("NEUTRAL", "")
    grey = active_colors.get("GREY", "")

    return f"[{level_color}{record.loglevel}{neutral}] {grey}{record.timestamp.strftime('%H:%M:%S')}{neutral} {record.message}"
