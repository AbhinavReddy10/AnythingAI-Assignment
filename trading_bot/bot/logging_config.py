
import logging

def setup_logging():
    logging.basicConfig(
        filename="bot.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s"
    )
