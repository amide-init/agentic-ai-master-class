# Lab 2 · API keys in .env — after "Load the key with python-dotenv"
# Setup (once): uv add python-dotenv  ·  cp .env.example .env
# Run: uv run 02_env.py
import os

from dotenv import load_dotenv

load_dotenv()                               # reads .env into the environment
key = os.getenv("GEMINI_API_KEY")

if key is None:
    print("No API key found — check your .env file")
else:
    print("Key loaded:", key[:4] + "****")  # never print the full key

# LIVE: rename .env to env.bak and run again — the "No API key" message shows
# LIVE: run  git status  — .env is not listed, because .gitignore hides it
