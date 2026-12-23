import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("DDATA_API_KEY")

URL = "https://suggestions.dadata.ru/suggestions/api/4_1/rs/suggest/country"
HEADERS = {
    "Content-Type" : "application/json",
    "Accept"       : "application/json",
    "Authorization": f"Token {API_KEY}",
}

def main():
    query = input()
    try:
        r = requests.post(URL, headers=HEADERS, json={"query": query}, timeout=10)
        r.raise_for_status()
        data = r.json()
        suggestions = data.get("suggestions", [])
        if not suggestions:
            print("Страны не найдены")
        else:
            for s in suggestions:
                print(s["value"], "—", s.get("data", {}).get("country", ""))
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")

if __name__ == "__main__":
    main()