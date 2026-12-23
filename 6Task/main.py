import requests
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="../.env")

API_KEY = os.getenv("DDATA_API_KEY")
URL = "https://suggestions.dadata.ru/suggestions/api/4_1/rs/suggest/address"

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "Authorization": f"Token {API_KEY}",
}

def main():
    address = input()
    try:
        r = requests.post(URL, headers=HEADERS, json={"query" : address, "count" : 1}, timeout = 10)
        r.raise_for_status()
        sug = r.json().get("suggestions", [])
        if not sug:
            print("Адресс не найден")
        else:
            postal = sug[0].get("data", {}).get("postal_code")
            print(postal if postal else "индекс не найден")
    except requests.RequestException as e:
        print(f"Ошибка запроса {e}")

if __name__ == "__main__":
    main()
