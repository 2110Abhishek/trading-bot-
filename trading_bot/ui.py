import streamlit as st
import os
from dotenv import load_dotenv
from bot.client import BinanceClient
from bot.orders import place_order

load_dotenv()

st.title("Trading Bot UI")

symbol = st.text_input("Symbol", "BTCUSDT")
side = st.selectbox("Side", ["BUY", "SELL"])
order_type = st.selectbox("Type", ["MARKET", "LIMIT"])
quantity = st.number_input("Quantity", value=0.001)
price = st.number_input("Price", value=30000.0)

if st.button("Place Order"):
    client = BinanceClient(
        os.getenv("API_KEY"),
        os.getenv("API_SECRET")
    )

    response = place_order(
        client,
        symbol,
        side,
        order_type,
        quantity,
        price
    )

    st.write(response)
