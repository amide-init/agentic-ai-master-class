"""Build Your First AI Agent: live demo for the Techvanto masterclass.

Setup:
    pip install openai python-dotenv
    Create a .env file next to this script containing:
        OPENAI_API_KEY=sk-...
    (add .env to .gitignore so the key never reaches GitHub)

Demo flow:
    python agent.py --llm-only   # Attempt 1: LLM alone fails (no live data, can't act)
    python agent.py              # Attempt 2: same LLM + tools works, notes.txt appears
"""
import json
import os
import sys
import urllib.parse
import urllib.request

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads .env into the environment
client = OpenAI()  # picks up OPENAI_API_KEY automatically
MODEL = os.getenv("MODEL", "gpt-6-luna")  # swap for any tool-calling model
GOAL = "What's the weather in Ranchi right now? Save it to my notes."
SYSTEM = {"role": "system",
          "content": "You are a helpful assistant. "
                     "Use a tool when you need live data or an action."}


# 1. Tools are plain Python functions
def get_weather(city):
    """Get the current live weather for a city."""
    url = f"https://wttr.in/{urllib.parse.quote(city)}?format=3"  # free, no API key
    try:
        return urllib.request.urlopen(url, timeout=10).read().decode().strip()
    except Exception:
        return f"{city}: +31°C, sunny (offline fallback)"  # keeps the live demo safe


def save_note(text):
    """Save a line of text to the user's notes file."""
    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return "saved to notes.txt"


TOOLS = {"get_weather": get_weather, "save_note": save_note}


# 2. Describe each tool to the LLM (JSON schema)
def tool_schema(name, **params):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": TOOLS[name].__doc__,
            "parameters": {
                "type": "object",
                "properties": {p: {"type": t} for p, t in params.items()},
                "required": list(params),
            },
        },
    }


schema = [
    tool_schema("get_weather", city="string"),
    tool_schema("save_note", text="string"),
]


# Attempt 1: just the LLM, no tools
def ask_llm_only(goal):
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": goal}],
    )
    return reply.choices[0].message.content


# Attempt 2: the agent loop (think -> act -> observe -> repeat)
def run_agent(goal):
    messages = [SYSTEM, {"role": "user", "content": goal}]
    while True:
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=schema,
            reasoning_effort="none",  # gpt-6-luna: tools on chat.completions need reasoning off
        ).choices[0].message
        if not reply.tool_calls:  # THINK: no more tools needed
            return reply.content
        messages.append(reply)
        for call in reply.tool_calls:  # ACT: run each tool
            args = json.loads(call.function.arguments)
            result = TOOLS[call.function.name](**args)
            print(f"-> {call.function.name}({args})\n   = {result}")
            messages.append({"role": "tool",  # OBSERVE
                             "tool_call_id": call.id, "content": result})


if __name__ == "__main__":
    if "--llm-only" in sys.argv:
        print(ask_llm_only(GOAL))
    else:
        print("\n" + run_agent(GOAL))