import requests

def main():
    amount_raw = input()
    code = input().strip().upper()

    try:
        amount = float(amount_raw)
    except ValueError:
        print("Ошибка: сумма должна быть числом")
        return
    
    URL = "https://www.cbr-xml-daily.ru/daily_json.js"

    try:
        r = requests.get(URL, timeout=20)
        r.raise_for_status()
        data = r.json()
        valutes = data.get("Valute", {})

        if code not in valutes:
            print(f"Валюта {code} не найдена")
        else:
            v = valutes[code]
            rate_per_unit = v["Value"] / v["Nominal"]
            converted = amount / rate_per_unit
            print(f"{amount} RUB = {converted:.2f} {code}")
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")


if __name__ == "__main__":
    main()