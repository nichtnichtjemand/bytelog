from datetime import datetime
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

    template = content["format"]["template"]
    template = template.replace("{level}", (level_color + record.loglevel + neutral))
    template = template.replace(
        "{timestamp}", (time + datetime.now().strftime("%H-%M-%S") + neutral)
    )
    template = template.replace("{message}", (message + record.message + neutral))

    return template


def read_theme(theme: str):

    local_path = Path(__file__).resolve().parent

    theme_path = (local_path / "themes" / (theme + ".toml")).resolve()

    with open(theme_path, "r", encoding="utf-8") as file:
        content = tomlkit.load(file)
    return content
