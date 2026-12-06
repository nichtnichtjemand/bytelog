from pathlib import Path
from typing import Any

import tomlkit

cwd = Path.cwd()

path = (Path.cwd() / "pyproject.toml").resolve()


def set_path(
    path_value: str | Path = cwd, config_file_name: str | Path = "pyproject.toml"
):
    global path
    path = (Path(path_value) / config_file_name).resolve()


def create_config():
    if not path.is_file():
        config = tomlkit.document()
    else:
        with open(path, "r", encoding="utf-8") as file:
            config = tomlkit.load(file)

    if "tool" not in config:
        config.add("tool", tomlkit.table())
    if "bytelog" not in config["tool"]:
        config["tool"].add("bytelog", tomlkit.table())

    config["tool"]["bytelog"].setdefault("logging-file-path", "logs.txt")
    config["tool"]["bytelog"].setdefault("write-file", False)

    write_config(config)


def get_full_config():
    if not path.is_file():
        open(path, "w", encoding="utf-8").close()
        create_config()

    with open(path, "r", encoding="utf-8") as file:
        config = tomlkit.load(file)
    return config


def write_config(config: tomlkit.TOMLDocument):
    with open(path, "w", encoding="utf-8") as f:
        tomlkit.dump(config, f)


def get_key(key: str) -> Any:
    config = get_full_config()
    try:
        return config["tool"]["bytelog"][key]
    except KeyError:
        create_config()
        try:
            return get_full_config()["tool"]["bytelog"][key]
        except KeyError:
            return None


def set_key(key: str, value: Any):
    config = get_full_config()

    if "tool" not in config:
        config.add("tool", tomlkit.table())

    if "bytelog" not in config["tool"]:
        config["tool"].add("bytelog", tomlkit.table())

    config["tool"]["bytelog"][key] = value

    write_config(config)
