import os
import time
import logging
from binance.client import Client
from dotenv import load_dotenv
from binance.exceptions import BinanceAPIException

load_dotenv()
logger = logging.getLogger("trading_bot")


class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv("BINANCE_API_KEY")
        self.api_secret = os.getenv("BINANCE_API_SECRET")

        if not self.api_key or not self.api_secret:
            raise Exception("API keys not found in .env")

        self.client = Client(self.api_key, self.api_secret, testnet=True)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    # ✅ Retry logic
    def create_order(self, **kwargs):
        for attempt in range(3):
            try:
                logger.info(f"API REQUEST: {kwargs}")
                response = self.client.futures_create_order(**kwargs)
                logger.info(f"API RESPONSE: {response}")
                return response
            except Exception as e:
                logger.error(f"API ERROR (Attempt {attempt+1}): {str(e)}")
                if attempt == 2:
                    raise
                time.sleep(2)

    def get_mark_price(self, symbol):
        data = self.client.futures_mark_price(symbol=symbol)
        return float(data["markPrice"])

    def get_usdt_balance(self):
        balances = self.client.futures_account_balance()
        for b in balances:
            if b["asset"] == "USDT":
                return float(b["balance"])
        return 0.0
    
    def get_order(self, symbol, order_id):
        try:
            return self.client.futures_get_order(symbol=symbol, orderId=order_id)
        except BinanceAPIException as e:
            if e.code == -2013:
                raise ValueError(f"Order {order_id} not found.")
            raise

    def cancel_order(self, symbol, order_id):
        try:
            return self.client.futures_cancel_order(symbol=symbol, orderId=order_id)
        except BinanceAPIException as e:
            if e.code == -2011:
                raise ValueError(f"Cannot cancel. Order {order_id} not found.")
            raise

    def get_open_orders(self, symbol):
        return self.client.futures_get_open_orders(symbol=symbol)
    
    