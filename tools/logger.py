import logging

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG) #будут писаться все сообщения от уровня DEBAG

    handler = logging.StreamHandler() #handler - это то, что пишет логи
    handler.setLevel(logging.DEBUG)

    formatter = logging.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger

logger = get_logger("PAGE")
logger.info("From info")
logger.warning("From warning")

