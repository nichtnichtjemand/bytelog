from datetime import datetime
from functools import cache
from pathlib import Path

import tomlkit

from . import records


def format_log(
    record: records.LogRecord, use_colors: bool = True, theme: str = "main"
) -> str:
    content = read_theme(theme)
    level_color = content["colors"][record.loglevel]
    neutral = content["colors"]["NEUTRAL"]
    time = content["colors"]["TIME"]
    message = content["colors"]["MESSAGE"]
    reset = "\u001b[0m"
    try:
        time_format = content["format"]["time_format"]
    except KeyError:
        time_format = "%H-%M-%S"

    if not use_colors:
        level_color, neutral, time, message, reset = "", "", "", "", ""

    template = content["format"]["template"]

    template = template.replace(
        "{level}", (level_color + record.loglevel + reset + neutral)
    )
    template = template.replace(
        "{timestamp}",
        (time + datetime.now().strftime(time_format) + reset + neutral),
    )
    template = template.replace(
        "{message}", (message + record.message + reset + neutral)
    )
    template += reset

    return template


@cache
def read_theme(theme: str):

    local_path = Path(__file__).resolve().parent

    theme_path = (local_path / "themes" / (theme + ".toml")).resolve()

    try:
        with open(theme_path, "r", encoding="utf-8") as file:
            content = tomlkit.load(file)
    except FileNotFoundError:
        raise ValueError("Theme not found: " + str(theme_path))
    return content
