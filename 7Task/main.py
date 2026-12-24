import requests

year_raw = input("Введите год: ")
try:
    year = int(year_raw)
except ValueError:
    print("Ошибка: год должен быть целым числом")
    raise SystemExit

URL = f"https://isdayoff.ru/api/getdata?year={year}&country=ru"

try:
    r = requests.get(URL, timeout=10)
    r.raise_for_status()
    data = r.text.strip()

    if data.lower().startswith("error"):
        print(f"API вернул ошибку: {data}")
    elif len(data) == 366:
        print("Високосный")
    elif len(data) == 365:
        print("Обычный")
    else:
        print(f"Неожиданная длина ответа: {len(data)}")
except requests.Timeout:
    print("Ошибка: превышен таймаут запроса")
except requests.ConnectionError:
    print("Ошибка: не удалось подключиться к API")
except requests.HTTPError as e:
    print(f"Ошибка HTTP: {e}")
except requests.RequestException as e:
    print(f"Ошибка запроса: {e}")