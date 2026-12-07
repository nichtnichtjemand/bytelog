# Bytelog
**Bytelog** is a lightweight Python logging library. *(Note: Currently a work in progress!)*

## Getting Started
### Installation
Install Bytelog via pip:

```bash
pip install bytelog
```

### Basic Usage
```python
import bytelog as bl

# Create a logger instance
logger = bl.Logger(
    name="examplelogger",  # Name of the logger (str)
    loglevel="INFO",  # Minimum level to log: "DEBUG", "INFO", "WARNING", "ERROR" (default: "DEBUG")
    config_path="path/to/your/project",  # Directory where logs and config files are read/created (default: current working directory)
    config_file_name="exampleconfig.toml",  # Config filename relative to `config_path`; supports `pyproject.toml` (default: "pyproject.toml")
    log_to_file=True,  # Write logs to `logs.txt` (default: False)
    theme="main",  # Name of the logging theme, see below (default: "main")
)

# Example log messages
logger.info("Logger initialized successfully.")
logger.warning("This is a warning message.")
```

## Themes
Bytelog supports custom themes. It searches them in `resources/themes`.
The following themes exist without any setup: `main`, `cyberpunk`, `dracula`, `hacker`, `highcontrast`.
It automatically fills missing fields.
You can create your own themes, here is an example:
```
[theme]
name = "highcontrast"
description = "High-contrast theme designed for critical environments."

[colors]
INFO = "\u001b[1;94m"
DEBUG = "\u001b[36m"
ERROR = "\u001b[41;97m"
WARNING = "\u001b[43;30m"
TIME = "\u001b[1;90m"
NEUTRAL = "\u001b[1m"
MESSAGE = "\u001b[97m"

[format]
template = "[{timestamp}] <{level}> {message}"
time_format = "%Y-%m-%d %H:%M:%S.%f"
```
There is a theme generator in docs/!

## Why I made this
I made this project because I always wanted to have an own python library, that is also downloadable with pip with pypi. So I chose a logging library, I'm sure I'll use it for myself somewhen when it isn't too full with bugs!

## Contributing
Feel free to create issues or PRs! I'm happy for every contribution, it doesn't matter what.
