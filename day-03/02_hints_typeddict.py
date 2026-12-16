# Lab 3 · Type hints and TypedDict — after "Annotated: a type plus extra info"
# Run: uv run 02_hints_typeddict.py
# Tip: open this file in VS Code and hover over the names to see the hints.
import operator
from typing import Annotated, Literal, NotRequired, TypedDict


# ---------- Part A: type hints are labels ----------
age: int = 21
name: str = "Riya"
cities: list[str] = ["Kolkata", "Mumbai"]
fares: dict[str, int] = {"Kolkata": 1200}
seat: str | None = None      # a str, or nothing yet


def total_fare(price: int, people: int = 1) -> int:
    return price * people


print(total_fare(1200, 3))   # 3600

# Python does NOT check hints — this runs fine (VS Code underlines it)
age = "twenty one"
print(age)                   # twenty one


# ---------- Part B: TypedDict = a dict with labelled keys ----------
class AgentState(TypedDict):
    messages: list[dict]
    steps: int


state: AgentState = {"messages": [], "steps": 0}
state["steps"] += 1
state["messages"].append({"role": "user", "content": "Trains to Kolkata?"})

print(state)          # {'messages': [{'role': 'user', 'content': 'Trains to Kolkata?'}], 'steps': 1}
print(type(state))    # <class 'dict'>  <- still a plain dict

# LIVE: a wrong value — VS Code warns, Python runs it anyway
bad: AgentState = {"messages": [], "steps": "one"}
print(bad)            # {'messages': [], 'steps': 'one'}


# ---------- Part C: more types — Literal, Union, nested, NotRequired ----------
class Message(TypedDict):
    role: Literal["user", "assistant", "tool"]   # only these 3
    content: str


class TripState(TypedDict):
    messages: list[Message]     # a list of Message dicts
    city: str | None            # Union: a str or None
    fare: int | float           # Union: an int or a float
    error: NotRequired[str]     # this key may be missing


trip: TripState = {"messages": [{"role": "user", "content": "Hi"}],
                   "city": None, "fare": 1200.5}
print(trip)            # no "error" key — that is allowed

# LIVE: VS Code warns on "admin" (not in the Literal), Python runs it anyway
odd: Message = {"role": "admin", "content": "Hello"}
print(odd)


# ---------- Part D: Annotated — a type plus extra info ----------
class GraphState(TypedDict):
    messages: Annotated[list, operator.add]   # type + extra info
    steps: int


# How LangGraph uses the extra info: add new messages to the old ones
old = ["Trains to Kolkata?"]
update = ["Found 3 trains"]
print(operator.add(old, update))   # ['Trains to Kolkata?', 'Found 3 trains']