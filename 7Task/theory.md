# Обработка ошибок API: Timeout, ConnectionError, HTTPError

## Иерархия requests:


RequestException

├── HTTPError          → r.raise_for_status() при 4xx/5xx

├── ConnectionError    → нет сети, DNS, отказ соединения

├── Timeout            → не уложились в timeout

├── TooManyRedirects

└── ...

Всегда передавайте timeout=.... raise_for_status() превращает 4xx/5xx в HTTPError.

Задача
Условие 
Разработать программу на языке Python, которая определяет, является ли введенный пользователем год високосным, с использованием публичного API https://www.isdayoff.ru/. 

Формат входных данных 

Вводится число (год). 

Формат выходных данных 

Выведите информацию о годе, строку: "Високосный"/"Обычный". Обработайте ошибку при вводе и ошибки при работе с API.

