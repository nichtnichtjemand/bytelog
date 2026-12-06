from datetime import datetime
from functools import cache
from pathlib import Path

import tomlkit

from . import config, records


def format_log(
    record: records.LogRecord,
    use_colors: bool = True,
    theme: str = "main",
    caller: tuple[str, str, str] | None = None,
) -> str:
    content = read_theme(theme)
    level_color = content["colors"][record.loglevel]
    neutral = content["colors"]["NEUTRAL"]
    time = content["colors"]["TIME"]
    message = content["colors"]["MESSAGE"]
    reset = "\u001b[0m"

    file = caller[0] if caller else ""
    line = caller[1] if caller else ""
    function = caller[2] if caller else ""
    file_color = content.get("file", {}).get(record.loglevel, neutral)
    line_color = content.get("line", {}).get(record.loglevel, neutral)
    function_color = content.get("function", {}).get(record.loglevel, neutral)

    try:
        time_format = content["format"]["time_format"]
    except KeyError:
        time_format = "%H:%M:%S"

    if not use_colors:
        (
            level_color,
            neutral,
            time,
            message,
            reset,
            file_color,
            line_color,
            function_color,
        ) = "", "", "", "", "", "", "", ""

    template = content["format"]["template"]

    template = template.replace(
        "{level}", (level_color + record.loglevel + reset + neutral)
    )
    template = template.replace(
        "{timestamp}",
        (time + datetime.now().strftime(time_format) + reset + neutral),
    )
    template = template.replace(
        "{file}",
        (file_color + file + reset + neutral),
    )
    template = template.replace(
        "{line}",
        (line_color + line + reset + neutral),
    )
    template = template.replace(
        "{function}",
        (function_color + function + reset + neutral),
    )
    template = template.replace(
        "{message}", (message + record.message + reset + neutral)
    )
    template += reset

    return template


@cache
def read_theme(theme: str):

    local_path = Path(__file__).resolve().parent
    project_path = config.cwd

    theme_path = (local_path / "themes" / (theme + ".toml")).resolve()
    project_theme_path = (
        project_path / "resources/themes" / (theme + ".toml")
    ).resolve()

    try:
        with open(project_theme_path, "r", encoding="utf-8") as file:
            content = tomlkit.load(file)
    except FileNotFoundError:
        try:
            with open(theme_path, "r", encoding="utf-8") as file:
                content = tomlkit.load(file)
        except FileNotFoundError:
            raise ValueError("Theme not found: " + theme)
    return content
