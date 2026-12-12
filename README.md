# Build Your First AI Agent

Course code for the **Build Your First AI Agent** masterclass. You will see why
a plain LLM call can't answer "What's the weather right now? Save it to my
notes.", then build an agent that can, first by hand and then with LangGraph.

## Watch the video

[![Build Your First AI Agent: watch on YouTube](https://img.youtube.com/vi/POd8TUGr4ok/hqdefault.jpg)](https://youtu.be/POd8TUGr4ok)

Click the image to watch the masterclass on YouTube: https://youtu.be/POd8TUGr4ok

## 30 Days of Agentic AI

This repo also holds the **30 Days of Agentic AI** course: one folder per day,
from Python basics to a deployed multi-agent system.

| Folder | Topic |
|--------|-------|
| [`day01/`](day01/) | Setup and Python basics: variables, strings, lists, dicts |

The masterclass code lives in [`demo/`](demo/).

## What's in the `demo/` folder

| File | What it is |
|------|------------|
| `hello.py` | Step 0: the smallest possible OpenAI call. One question in, one answer out. |
| `agent.py` | Step 1: an agent written by hand in plain Python (tools, JSON schemas, and the agent loop). |
| `agentV2.py` | Step 2: the same agent rebuilt with **LangGraph**. |
| `agent_graph.png` | A picture of the LangGraph agent (made by `agentV2.py --save-graph`). |
| `notes.txt` | The "notes file" the agent writes to. Created automatically. |
| `requirements.txt` | Python packages you need. |

## Prerequisites

- Python 3.10 or newer
- An OpenAI API key: https://platform.openai.com/api-keys
- Internet access (the weather tool calls the free https://wttr.in service; no key needed)

## Setup

```bash
# 1. Get into the project folder (the repo root)
cd course

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# 3. Install the packages
pip install -r demo/requirements.txt

# 4. Add your API key (.env lives in the repo root)
cp .env.example .env               # Windows: copy .env.example .env

# 5. Go into the demo folder to run the lessons
cd demo
```

Open `.env` in the repo root and replace the placeholder with your real key:

```
OPENAI_API_KEY=sk-...
```

> **Never commit `.env`.** It's already listed in `.gitignore` so your key
> stays off GitHub.

### Choosing a model (optional)

`agent.py` and `agentV2.py` use the model in the `MODEL` environment variable,
or `gpt-6-luna` if it isn't set. To use a different tool-calling model, add a
line to `.env`:

```
MODEL=gpt-4o-mini
```

If you switch to a non-reasoning model such as `gpt-4o-mini`, remove the
`reasoning_effort="none"` argument in `agent.py` (inside `run_agent`) and in
`agentV2.py` (where `llm = ChatOpenAI(...)` is created). That setting is only
needed for reasoning models.

## Run the lessons

Run every command below from inside `demo/`.

### Step 0: your first LLM call

```bash
python hello.py
```

Asks the model "what is today's date?". Notice it can't know: an LLM on its
own has no live data.

### Step 1: an agent from scratch (`agent.py`)

**Attempt 1, LLM only.** This fails because the model has no live weather
and can't save files:

```bash
python agent.py --llm-only
```

**Attempt 2, LLM + tools.** The agent calls `get_weather`, then `save_note`,
then answers:

```bash
python agent.py
```

Example output:

```
-> get_weather({'city': 'Ranchi'})
   = Ranchi: ☀️  +27°C
-> save_note({'text': 'Weather in Ranchi right now: 27°C, sunny.'})
   = saved to notes.txt

The weather in Ranchi is 27°C and sunny. I've saved it to your notes.
```

Check `notes.txt` and you'll see the new line.

### Step 2: the same agent with LangGraph (`agentV2.py`)

```bash
python agentV2.py --llm-only     # Attempt 1: LLM alone
python agentV2.py                # Attempt 2: LangGraph agent with tools
python agentV2.py --save-graph   # Attempt 2 + save a picture of the graph
```

`--save-graph` writes `agent_graph.png`. Drawing the PNG uses the
mermaid.ink web service. If you're offline, it saves the Mermaid source to
`agent_graph.mmd` instead.

## How the agent works

Every agent here runs the same loop:

```
        ┌──────────────────────────────┐
        ▼                              │
  THINK (LLM decides)  ──tool call──▶  ACT (run the tool)
        │                              │
        │                              ▼
        │                     OBSERVE (send result back to the LLM)
        │
   no more tool calls
        ▼
     final answer
```

1. **Tools are plain Python functions.** `get_weather(city)` and `save_note(text)`.
2. **The LLM is told the tools exist**, through a JSON schema that lists each
   tool's name, description and parameters.
3. **The loop.** The LLM either asks for a tool call or gives a final answer.
   Tool results are added to the conversation and the LLM is called again.

| Concept | `agent.py` (by hand) | `agentV2.py` (LangGraph) |
|---------|----------------------|--------------------------|
| Define a tool | plain function | function + `@tool` decorator |
| Tool schema | `tool_schema()` builds the JSON | generated from type hints and docstring |
| Agent loop | `while True:` in `run_agent()` | `StateGraph` with `think` and `tools` nodes |
| Stop condition | `if not reply.tool_calls` | `tools_condition` |

## Try it yourself

- Change `GOAL` at the top of `agent.py` to a different city or request.
- Add a new tool, such as `get_time(city)` or `calculator(expression)`:
  - In `agent.py`: write the function, add it to `TOOLS`, and add a
    `tool_schema(...)` entry to `schema`.
  - In `agentV2.py`: write the function with `@tool` and add it to `TOOLS`.
- Print the whole `messages` list in `agent.py` to see what the LLM sees on
  each turn.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `OpenAIError: The api_key client option must be set` | `.env` is missing or has no `OPENAI_API_KEY`. Put `.env` in the repo root (next to `.env.example`) and run the scripts from `demo/`. |
| `model_not_found` or a 404 about the model | Your account can't use that model. Set `MODEL=` in `.env` to one you have access to. |
| Error about `reasoning_effort` | You're on a non-reasoning model. Remove `reasoning_effort="none"` (see [Choosing a model](#choosing-a-model-optional)). |
| `ModuleNotFoundError` | Activate the virtual environment and run `pip install -r demo/requirements.txt`. |
| Weather shows "(offline fallback)" | wttr.in couldn't be reached. The demo keeps going with fake data. |
