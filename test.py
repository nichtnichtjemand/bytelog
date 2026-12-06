import bytelog as bl

# Create a logger instance
logger = bl.Logger(
    name="examplelogger",
    loglevel="INFO",
    config_file_name="exampleconfig.toml",
    log_to_file=True,
    theme="main",
)

# Example log messages
logger.info("Logger initialized successfully.")
logger.warning("This is a warning message.")
