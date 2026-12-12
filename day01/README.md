# Day 1 — Setup and Python Basics

Part of **30 Days of Agentic AI**. Today: what an AI agent is, a working
Python setup, and the four Python building blocks every agent uses:
variables, strings, lists and dicts.

## Setup

Install [uv](https://docs.astral.sh/uv/), then let it install Python for you:

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# Mac / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

uv --version
uv python install 3.12
```

## Run the scripts

From inside `day01/`:

```bash
uv run main.py           # "your setup works!"
uv run 01_variables.py   # describe an agent with variables and types
uv run 02_strings.py     # build a greeting and a system prompt with f-strings
uv run 03_lists.py       # the agent's list of tools
uv run 04_dicts.py       # agent config as a dict; a chat as a list of dicts
```

All four scripts tell one story: we describe an agent called **StudyBuddy**.
They end with the big idea: an LLM chat is a **list of dicts**. On Day 7 we
send that exact `messages` list to a real LLM.

## In-class exercise

Edit `04_dicts.py`:

1. Change the agent's name and model to your own choice
2. Add a new tool `"translator"` to `agent["tools"]`
3. Append one more user message and one assistant reply to `messages`
4. Run it and paste the output in `#day-01`

## Homework: My Profile Card

Write `profile_card.py` that prints a boxed card with your name, city, 3 skills
and your goal for this course. Use at least 3 variables, one list (your skills),
one dict (your profile) and f-string alignment (`:<`, `:^`).

```
+--------------------------------------------+
|              MY PROFILE CARD               |
+--------------------------------------------+
| Name    : Riya Sharma                      |
| City    : Ranchi                           |
| Skills  : Python, HTML, Git                |
+--------------------------------------------+
| Goal: Build my first AI agent in 30 days   |
+--------------------------------------------+
```

Submit in `#day-01`: a screenshot of `uv --version`, the card's output, and a
link to your GitHub repo with a `day01/` folder.

`profile_card_solution.py` is the instructor solution. Try it yourself first!

**Tomorrow (Day 2):** control flow, functions and JSON.
