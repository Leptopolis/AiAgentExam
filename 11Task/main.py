import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

settings = input("Дополнительные настройки (например, 'сказка про рыбака'): ").strip()

prompt = f"""
A (Audience): ребёнок 5–7 лет.
U (Understanding): нужно составить добрую сказку на ночь с учётом пожеланий: {settings}.
T (Tone): мягкий, спокойный, сказочный.
O (Output): сказка объёмом 150–250 слов, с началом, развитием и добрым концом.
M (Mode): ты — детский сказочник.
A (Action): напиши сказку на ночь.
T (Type): волшебная сказка.
"""

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8,
        max_tokens=700,
    )
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Ошибка: {e}")