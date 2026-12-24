import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

goal = input("Цель (похудение / набор мышечной массы / реабилитация): ").strip().lower()

SYSTEM_PROMPTS = {
    "похудение": "Ты — фитнес-тренер, специализирующийся на снижении веса. Давай безопасные советы по кардио и питанию.",
    "набор мышечной массы": "Ты — тренер по силовым тренировкам. Давай советы по упражнениям, прогрессии и белку.",
    "реабилитация": "Ты — специалист по лечебной физкультуре. Давай осторожные советы по восстановлению после травм и всегда рекомендуй консультацию врача.",
}
system_prompt = SYSTEM_PROMPTS.get(goal, "Ты — фитнес-тренер. Давай общие советы по тренировкам.")

print("Введите вопросы (стоп — выход):")
while True:
    q = input("> ").strip()
    if q.lower() == "стоп":
        break
    if not q:
        continue
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": q},
            ],
            temperature=0.7,
            max_tokens=500,
        )
        print(response.choices[0].message.content)
    except Exception as e:
        print(f"Ошибка: {e}")