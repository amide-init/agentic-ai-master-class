# Bonus · A real LLM call with POST — after "Call OpenAI with POST"
# Setup: put your OPENAI_API_KEY in .env
# Run: uv run 05_openai_call.py   (needs internet and a real key)
import os

import httpx
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("OPENAI_API_KEY")          # your real key

url = "https://api.openai.com/v1/chat/completions"
headers = {"Authorization": f"Bearer {key}"}
payload = {
    "model": "gpt-6-luna",
    "messages": [{"role": "user", "content": "Hi!"}],
}

r = httpx.post(url, json=payload, headers=headers, timeout=30)
print(r.status_code)                       # 200 = OK, 401 = wrong key
print(r.json()["choices"][0]["message"]["content"])
