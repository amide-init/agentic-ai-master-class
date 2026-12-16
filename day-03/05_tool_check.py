# Lab 6 · Check before you run a tool — after "Check before you run a tool"
# Run: uv run 05_tool_check.py
import json

from pydantic import BaseModel, Field, ValidationError


# 1. The tool — a normal function
def search_trains(to: str, date: str = "tomorrow", passengers: int = 1) -> str:
    return f"Found 3 trains to {to} · {date} · {passengers} passenger(s)"


# 2. Its arguments as a Pydantic model (same fields)
class SearchTrainsArgs(BaseModel):
    """Find trains to a city."""
    to: str = Field(description="Destination city, e.g. Kolkata")
    date: str = Field("tomorrow", description="Travel date")
    passengers: int = Field(1, ge=1, le=6, description="1 to 6 people")


# 3. The tool description we send to the LLM
tool = {
    "name": "search_trains",
    "description": "Find trains to a city.",
    "parameters": SearchTrainsArgs.model_json_schema(),
}
print(json.dumps(tool, indent=2))


# 4. Pretend replies from the LLM — check first, then run
replies = [
    '{"to": "Kolkata", "date": "Friday"}',   # valid
    '{"to": "Mumbai", "passengers": "2"}',   # "2" is converted to 2
    '{"date": "Friday"}',                    # missing "to"
]

for reply in replies:
    print("\nLLM sent:", reply)
    try:
        args = SearchTrainsArgs.model_validate_json(reply)
        print("Tool result:", search_trains(**args.model_dump()))
    except ValidationError as e:
        print("Send back to the LLM:", e.errors()[0]["loc"], e.errors()[0]["msg"])
