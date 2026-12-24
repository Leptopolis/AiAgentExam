import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(dotenv_path="../.env")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

n_raw = input("Сколько ингредиентов? ").strip()
try:
    n = int(n_raw)
except ValueError:
    print("Ошибка: нужно число")
    raise SystemExit

ingredients = [input(f"Ингредиент {i+1}: ").strip() for i in range(n)]
if not ingredients:
    print("Список ингредиентов пуст")
    raise SystemExit

prompt = (
    "Придумай ровно три простых рецепта блюд из следующих ингредиентов: "
    + ", ".join(ingredients)
    + ". Для каждого рецепта укажи название и краткие шаги приготовления."
)

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=600,
    )
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Ошибка OpenAI API: {e}")