import requests
import json
import csv
from datetime import datetime
import os

# API endpoint
url = "https://api.coingecko.com/api/v3/simple/price"

# Coins to track
coins = ["bitcoin", "ethereum", "solana"]

params = {
    "ids": ",".join(coins),
    "vs_currencies": "usd"
}

csv_file = "crypto_price_history.csv"

try:
    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        results = []

        print("\n===== Live Crypto Prices =====")
        print("Updated:", timestamp)

        for coin in coins:
            price = data[coin]["usd"]

            record = {
                "timestamp": timestamp,
                "coin": coin.title(),
                "price_usd": price
            }

            results.append(record)

            print(f"{coin.title()}: ${price}")

        # Save JSON
        with open("crypto_prices.json", "w") as json_file:
            json.dump(results, json_file, indent=4)

        # Save CSV
        file_exists = os.path.isfile(csv_file)

        with open(csv_file, mode="a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["timestamp", "coin", "price_usd"])

            for item in results:
                writer.writerow([
                    item["timestamp"],
                    item["coin"],
                    item["price_usd"]
                ])

        print("\nData saved to crypto_prices.json")
        print("Data saved to crypto_price_history.csv")

    else:
        print("Failed to fetch crypto prices.")

except requests.exceptions.RequestException:
    print("Internet connection error.")