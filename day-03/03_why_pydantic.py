# Lab 4 · TypedDict vs Pydantic — after "Why we need Pydantic"
# Run: uv run 03_why_pydantic.py
import json
from typing import TypedDict

from pydantic import BaseModel, ValidationError

# The same tool call from the LLM — with a mistake: "two" instead of 2
reply = '{"to": "Kolkata", "passengers": "two"}'


# ---------- TypedDict: a label, no check ----------
class TrainArgsDict(TypedDict):
    to: str
    passengers: int


args: TrainArgsDict = json.loads(reply)
print("TypedDict loaded it, no error:", args)
try:
    print(args["passengers"] + 1)
except TypeError as e:
    print("...but it crashes later:", e)   # can only concatenate str (not "int") to str


# ---------- Pydantic: checks at the door ----------
class TrainArgs(BaseModel):
    to: str
    passengers: int


try:
    TrainArgs.model_validate_json(reply)
except ValidationError as e:
    print("Pydantic stops it right away:")
    print(e)
