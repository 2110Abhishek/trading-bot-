import argparse
import os
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.orders import place_order
from bot.logging_config import setup_logging

load_dotenv()
setup_logging()

parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", choices=["BUY", "SELL"], required=True)
parser.add_argument("--type", choices=["MARKET", "LIMIT", "STOP"], required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)
parser.add_argument("--stop_price", type=float)

args = parser.parse_args()

client = BinanceClient(
    os.getenv("API_KEY"),
    os.getenv("API_SECRET")
)

print("\nOrder Summary")
print(vars(args))

response = place_order(
    client,
    args.symbol,
    args.side,
    args.type,
    args.quantity,
    args.price,
    args.stop_price
)

print("\nOrder Response:")
print(response)
