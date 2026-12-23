# Билет 3: Api, библиотека request

## API

API - спобос взаимодействия программ. REST API работает по протоколу HTTP

Методы HTTP: GET (получить), POST (создать/отправить), PUT, DELETE

Ответ приходит в формате JSON

## Библиотека request

import requests

Методы: requests.get(url, params= , headers= ), requests.post(url, json=), 
r.status_code(), r.json(), r.text, r.raise_for_status().

## Задача

Условие 

Напишите программу на Python, которая запрашивает у пользователя строку -название страны (или его часть). Для каждой найденной страны нужно вывести полное официальное наименование. 

Для поиска используется API https://dadata.ru/. 
