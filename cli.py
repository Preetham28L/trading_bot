import argparse
import traceback
from bot.orders import OrderExecutor
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import setup_logger

logger = setup_logger()


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)

    parser.add_argument("--side", choices=["BUY", "SELL"])
    parser.add_argument("--type", choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float)
    parser.add_argument("--price", type=float)

    parser.add_argument("--order-id", type=int)
    parser.add_argument("--cancel-order-id", type=int)
    parser.add_argument("--show-orders", action="store_true")

    args = parser.parse_args()

    executor = OrderExecutor()

    try:
        # ✅ Show open orders
        if args.show_orders:
            orders = executor.client.get_open_orders(args.symbol)

            print("\n📋 Open Orders")
            print("-" * 50)
            for o in orders:
                print(f"ID: {o['orderId']} | Status: {o['status']} | Qty: {o['origQty']}")
            print("-" * 50)
            return

        # ✅ Fetch order
        if args.order_id:
            order = executor.client.get_order(args.symbol, args.order_id)

            print("\n📊 Order Status")
            print("-" * 50)
            print(f"Order ID     : {order['orderId']}")
            print(f"Status       : {order['status']}")
            print(f"Executed Qty : {order['executedQty']}")
            print(f"Avg Price    : {order['avgPrice']}")
            print("-" * 50)
            return

        # ✅ Cancel order
        if args.cancel_order_id:
            result = executor.client.cancel_order(args.symbol, args.cancel_order_id)

            print("\n❌ Order Cancelled")
            print(result)
            return

        # ✅ Place order
        validate_symbol(args.symbol)
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.type, args.price)

        print("\n📌 Order Summary")
        print("-" * 50)
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")
        if args.type == "LIMIT":
            print(f"Price    : {args.price}")
        print("-" * 50)

        result = executor.place_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n📊 Final Execution")
        print("-" * 50)
        print(f"Order ID     : {result['orderId']}")
        print(f"Status       : {result['status']}")
        print(f"Executed Qty : {result['executedQty']}")
        print(f"Avg Price    : {result['avgPrice']}")
        print("-" * 50)

        print("\n✅ Trade Completed Successfully!")

    except Exception as e:
        print("\n❌ Error:", str(e))
        traceback.print_exc()
        logger.error(str(e))


if __name__ == "__main__":
    main()