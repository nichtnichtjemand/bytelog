import bytelog

logger = bytelog.Logger("testlogger")

logger.info("This is an info log")
logger.debug("This is a debug log")
logger.error("This is an error log")

print(f"Logger name: {logger.name}")
print(f"Logger loglevel: {logger.loglevel}")
