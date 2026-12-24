import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

messages = [
    {"role": "system", "content": "Ты — методист школы. Давай рекомендации по проведению занятий, учитывая предыдущие вопросы."}
]

print("Введите вопросы (стоп — выход):")
while True:
    q = input("> ").strip()
    if q.lower() == "стоп":
        break
    if not q:
        continue

    messages.append({"role": "user", "content": q})

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        )
        answer = response.choices[0].message.content
        print(answer)
        messages.append({"role": "assistant", "content": answer})
    except Exception as e:
        print(f"Ошибка: {e}")
        # убираем последний user, чтобы не ломать историю
        messages.pop()