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
    content = _get_theme(theme)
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

    template = content.get("format", {}).get(
        "template", "{timestamp} [{level}] {file}:{line} » {message}"
    )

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
def _read_theme(theme: str):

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


DEFAULT_THEME = {
    "theme": {
        "name": "default",
        "description": "Fallback theme",
    },
    "colors": {
        "INFO": "\u001b[44;97m",
        "DEBUG": "\u001b[45;97m",
        "ERROR": "\u001b[41;97m",
        "WARNING": "\u001b[43;30m",
        "TIME": "\u001b[90m",
        "NEUTRAL": "\u001b[0m",
        "MESSAGE": "\u001b[97m",
    },
    "format": {
        "template": "{timestamp} [{level}] {file}:{line} » {message}",
        "time_format": "%H-%M-%S",
    },
}


@cache
def _get_theme(theme: str):
    try:
        content = _read_theme(theme) or {}
    except ValueError:
        try:
            content = _read_theme("main")
            print(f"Bytelog: Warning: Theme {theme} is unknown, fallback to 'main'")
        except ValueError:
            content = DEFAULT_THEME
            print(
                "Bytelog: Error: It seems like the library got corrupted. Theme main is unknown, fallback to DEFAULT_THEME"
            )

    raw_colors = content.get("colors", {})
    raw_format = content.get("format", {})

    NEUTRAL = raw_colors.get("NEUTRAL") or DEFAULT_THEME["colors"]["NEUTRAL"]
    RESET = "\u001b[0m"

    colors = {
        "INFO": raw_colors.get("INFO") or DEFAULT_THEME["colors"]["INFO"],
        "DEBUG": raw_colors.get("DEBUG") or DEFAULT_THEME["colors"]["DEBUG"],
        "ERROR": raw_colors.get("ERROR") or DEFAULT_THEME["colors"]["ERROR"],
        "WARNING": raw_colors.get("WARNING") or DEFAULT_THEME["colors"]["WARNING"],
        "TIME": raw_colors.get("TIME") or NEUTRAL,
        "MESSAGE": raw_colors.get("MESSAGE") or NEUTRAL,
        "NEUTRAL": NEUTRAL,
        "FILE": raw_colors.get("FILE") or NEUTRAL,
        "LINE": raw_colors.get("LINE") or NEUTRAL,
        "FUNCTION": raw_colors.get("FUNCTION") or NEUTRAL,
        "RESET": RESET,
    }

    template = raw_format.get("template") or DEFAULT_THEME["format"]["template"]
    time_format = (
        raw_format.get("time_format") or DEFAULT_THEME["format"]["time_format"]
    )
    format = {"template": template, "time_format": time_format}

    return {"colors": colors, "format": format}
