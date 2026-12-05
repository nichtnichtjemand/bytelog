from pathlib import Path
from typing import Any

import tomlkit

path = (Path.cwd() / "pyproject.toml").resolve()


def set_path(path_value: str):
    global path
    path = (Path(path_value) / "pyproject.toml").resolve()


def create_config():
    with open(path, "r", encoding="utf-8") as file:
        config = tomlkit.load(file)
    if "tool" not in config:
        config["tool"] = tomlkit.table()
    config["tool"]["bytelog"] = {}

    write_config(config)


def get_full_config():
    with open(path, "r", encoding="utf-8") as file:
        config = tomlkit.load(file)
    return config


def write_config(config: tomlkit.TOMLDocument):
    with open(path, "w", encoding="utf-8") as f:
        tomlkit.dump(config, f)


def get_key(key: str):
    config = get_full_config()
    try:
        return config["tool"]["bytelog"][key]
    except KeyError:
        return None


def set_key(key: str, value: Any):
    config = get_full_config()
    config["tool"]["bytelog"][key] = value

    write_config(config)
