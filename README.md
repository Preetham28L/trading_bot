# Binance Futures Trading Bot

## 🚀 Features
- Place MARKET and LIMIT orders
- Real-time order status tracking
- Cancel active orders
- View open orders
- Input validation (price, quantity, notional)
- Retry mechanism for API calls
- Clean CLI interface

## 🛠️ Tech Stack
- Python
- Binance Futures API
- dotenv
- argparse

## ⚙️ Setup

```bash
git clone <repo>
cd trading_bot
pip install -r requirements.txt
cp .env.example .env

▶️ Usage
Place Order
- python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

Limit Order
- python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 90000

Check Order
- python cli.py --symbol BTCUSDT --order-id <id>

Cancel Order
- python cli.py --symbol BTCUSDT --cancel-order-id <id>

Open Orders
- python cli.py --symbol BTCUSDT --show-orders