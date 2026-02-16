import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

client = Client(api_key, api_secret, testnet=True)

print(client.get_server_time())
print(client.futures_account_balance())
