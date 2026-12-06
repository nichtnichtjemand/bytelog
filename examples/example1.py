import bytelog

logger = bytelog.Logger(
    "testlogger",
    config_file_name="testconfig.toml",
    log_to_file=True,
    theme="highcontrast",
)

logger.debug("This is a debug log")
logger.info("This is an info log")
logger.warning("This is a warning log")
logger.error("This is an error log")

logger.info(f"Logger loglevel: {logger.loglevel}")
logger.info("Changing loglevel to INFO")

logger.loglevel = "INFO"

logger.debug("This is a debug log")
logger.info("This is an info log")
logger.warning("This is a warning log")
logger.error("This is an error log")

print(f"Logger loglevel: {logger.loglevel}")
