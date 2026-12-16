from pydantic import BaseModel, ValidationError

# 1. The tool — a normal function
def search_trains(to: str, date: str = "tomorrow") -> str:
    return f"Found 3 trains to {to} {date}"

# 2. Its arguments as a Pydantic model (same fields)
class SearchTrainsArgs(BaseModel):
    to: str
    date: str = "tomorrow"

# 3. Check the LLM's JSON first, then run the tool
reply = '{"to": "Kolkata", "date": "Friday"}'
try:
    args = SearchTrainsArgs.model_validate_json(reply)
    print(search_trains(**args.model_dump()))   # Found 3 trains...
except ValidationError as e:
    print(e)    # send this back to the LLM

step : "Book a train ticket to mumbai for tomorrow"
llms_reply = '{"to": "Mumbai", date": "tomorrow"}'
 args = SearchTrainsArgs.model_validate_json(reply)
 