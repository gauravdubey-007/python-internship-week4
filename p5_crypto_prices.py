"""Practice 5: Fetch live cryptocurrency prices.

Uses the free CoinGecko API (no API key needed).
Install requests first:  pip install requests
"""

import requests

API_URL = "https://api.coingecko.com/api/v3/simple/price"
COINS = ["bitcoin", "ethereum", "dogecoin", "solana", "ripple"]


def get_prices(coins, currencies=("usd", "inr")):
    params = {"ids": ",".join(coins), "vs_currencies": ",".join(currencies)}
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def main():
    print("=== Live Crypto Prices ===")
    try:
        prices = get_prices(COINS)
    except requests.exceptions.RequestException as e:
        print(f"Could not fetch prices: {e}")
        return

    print(f"\n{'Coin':<12}{'USD':>14}{'INR':>16}")
    print("-" * 42)
    for coin in COINS:
        if coin in prices:
            usd = prices[coin].get("usd", 0)
            inr = prices[coin].get("inr", 0)
            print(f"{coin.title():<12}{usd:>14,.2f}{inr:>16,.2f}")


if __name__ == "__main__":
    main()
