import bytelog

logger = bytelog.Logger("testlogger")
logger.set_config_file(filename="testconfig.toml")
logger.set_key("write-file", True)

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
