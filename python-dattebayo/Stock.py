import requests
import time
import telebot

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

bot = telebot.TeleBot(BOT_TOKEN)

STOCK_SYMBOL = "AAPL"
API_KEY = "YOUR_ALPHA_VANTAGE_API_KEY"

def get_stock_price():
    url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={STOCK_SYMBOL}&apikey={API_KEY}"
    data = requests.get(url).json()
    price = data["Global Quote"]["05. price"]
    return float(price)

last_price = None

while True:
    try:
        price = get_stock_price()

        if last_price and abs(price - last_price) > 1:
            bot.send_message(CHAT_ID, f"{STOCK_SYMBOL} price changed: {price}")

        last_price = price
        time.sleep(60)

    except Exception as e:
        print(e)
        time.sleep(60)