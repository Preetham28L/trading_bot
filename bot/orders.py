import time
import logging
from bot.client import BinanceClient

logger = logging.getLogger("trading_bot")


class OrderExecutor:
    def __init__(self):
        self.client = BinanceClient()

    def wait_for_fill(self, symbol, order_id, timeout=10):
        for _ in range(timeout):
            order = self.client.get_order(symbol, order_id)
            status = order.get("status")

            if status in ["FILLED", "PARTIALLY_FILLED"]:
                return order

            time.sleep(1)

        return order

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            # ✅ Balance check
            balance = self.client.get_usdt_balance()
            if balance <= 0:
                raise ValueError("Insufficient USDT balance")

            # ✅ Market price
            mark_price = self.client.get_mark_price(symbol)

            # ✅ Notional validation
            notional = quantity * mark_price
            if notional < 100:
                raise ValueError(
                    f"Order notional too small: {notional:.2f} USDT (min 100 USDT)"
                )

            # ✅ Price validation
            if order_type == "LIMIT":
                if side == "SELL" and price < mark_price:
                    raise ValueError(f"SELL price must be >= {mark_price}")

                if side == "BUY" and price > mark_price:
                    raise ValueError(f"BUY price must be <= {mark_price}")

            order_data = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity,
            }

            if order_type == "LIMIT":
                order_data.update({
                    "price": price,
                    "timeInForce": "GTC"
                })

            response = self.client.create_order(**order_data)
            order_id = response.get("orderId")

            updated = self.wait_for_fill(symbol, order_id)

            return {
                "orderId": order_id,
                "status": updated.get("status"),
                "executedQty": updated.get("executedQty"),
                "avgPrice": updated.get("avgPrice", "N/A")
            }

        except Exception as e:
            logger.error(f"Order execution failed: {str(e)}")
            raise