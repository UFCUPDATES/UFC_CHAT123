import asyncio
from os import getenv

import aiohttp
from g4f.client import AsyncClient

# Keys Heroku Config Vars mein daalo, yahan mat likho.
# Ek se zyada key ho to comma se alag karo: key1,key2
APIS = [
    ("GROQ_API_KEY", "https://api.groq.com/openai/v1/chat/completions", "openai/gpt-oss-20b"),
    ("OPENROUTER_API_KEY", "https://openrouter.ai/api/v1/chat/completions", "openrouter/free"),
    ("GEMINI_API_KEY", "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", "gemini-flash-latest"),
]


async def ask_ai(prompt: str) -> str:
    messages = [{"role": "user", "content": prompt}]

    # Pehle GPT-4 (free g4f)
    try:
        response = await asyncio.wait_for(
            AsyncClient().chat.completions.create(model="gpt-4", messages=messages),
            timeout=8,
        )
        answer = (response.choices[0].message.content or "").strip()
        if answer:
            return answer
    except Exception as e:
        print(f"GPT-4 fail: {type(e).__name__}")

    # Ek key band ho to agli try hogi
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=8)) as session:
        for name, url, model in APIS:
            for key in getenv(name, "").split(","):
                if not key.strip():
                    continue
                try:
                    async with session.post(
                        url,
                        headers={"Authorization": f"Bearer {key.strip()}"},
                        json={"model": model, "messages": messages},
                    ) as r:
                        r.raise_for_status()
                        data = await r.json()
                    answer = (data["choices"][0]["message"]["content"] or "").strip()
                    if answer:
                        return answer
                except Exception as e:
                    print(f"{name} fail: {type(e).__name__}")

    return "Thoda sa ruk jao na 🥀"
