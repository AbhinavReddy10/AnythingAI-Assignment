
import logging

class BinanceClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str):
        self.client = (key=api_key, secret=api_secret, base_url=base_url)
        self.logger = logging.getLogger(__name__)

    def place_order(self, **kwargs):
        self.logger.info(f"Placing order: {kwargs}")
        try:
            response = self.client.new_order(**kwargs)
            self.logger.info(f"Order response: {response}")
            return response
        except Exception as e:
            self.logger.exception("API error")
            raise
