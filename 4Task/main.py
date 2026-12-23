import requests


def main():
    year = int(input())
    month = int(input())
    url = f"https://isdayoff.ru/api/getdata?year={year}&month={month}&country=ru"
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        data = r.text.strip()

        if data.lower().startswith("error"):
            print("API вернул ошибку")
        else:
            for i, ch in enumerate(data, start=1):
                status = "выходной" if ch == "1" else "рабочий"
                print(f"{i}день {status}")
    except requests.RequestException as e:
        print(f"Ошибка запроса: {e}")

if __name__ == "__main__":
    main()