from . import records


def format_log(record: records.LogRecord):
    formatted = (
        f"[{record.loglevel}] {record.timestamp.strftime('%H:%M:%S')} {record.message}"
    )
    return formatted
