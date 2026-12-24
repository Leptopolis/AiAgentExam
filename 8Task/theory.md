# Билет 8. LLM. Работа с OpenAI API

LLM (Large Language Model) — большая языковая модель, генерирующая текст по промпту. 

OpenAI API: client = OpenAI(api_key=...), client.chat.completions.create(model=..., messages=[...]). Ответ: response.choices[0].message.content. Параметры: temperature (креативность), max_tokens.