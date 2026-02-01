import json, os
from config import PRICES, PRICE_FILE

def load_prices():
    if os.path.exists(PRICE_FILE):
        with open(PRICE_FILE) as f:
            return {int(k): v for k, v in json.load(f).items()}
    return PRICES.copy()

def save_prices(prices):
    with open(PRICE_FILE, "w") as f:
        json.dump(prices, f)
