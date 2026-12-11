import sys

import requests

API_KEY = "Api Key"
URL = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        price = float(response.json()["data"]["priceUsd"])
    except (requests.RequestException, KeyError, TypeError, ValueError):
        sys.exit("Could not retrieve the Bitcoin price")

    print(f"${n * price:,.4f}")


if __name__ == "__main__":
    main()
