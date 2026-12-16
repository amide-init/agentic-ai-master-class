# Lab 5 · Pydantic basics — after "Add descriptions and limits"
# Setup (once): uv add pydantic
# Run: uv run 04_pydantic_basics.py
from pydantic import BaseModel, Field, ValidationError


# ---------- 1. Your first model: it converts ----------
class Train(BaseModel):
    name: str
    to: str
    price: int


t = Train(name="Rajdhani Express", to="New Delhi", price="2450")
print(t)                # name='Rajdhani Express' to='New Delhi' price=2450
print(t.price + 50)     # 2500  <- "2450" became a real int


# ---------- 2. Bad data? A clear error ----------
try:
    Train(name="Duronto", to="Mumbai", price="cheap")
except ValidationError as e:
    print(e)            # price: Input should be a valid integer ...

try:
    Train(name="Duronto", price=1800)
except ValidationError as e:
    print(e)            # to: Field required


# ---------- 3. JSON straight into a model ----------
class TrainSearch(BaseModel):
    to: str
    date: str = "tomorrow"


llm_reply = '{"to": "Kolkata", "date": "Friday"}'
args = TrainSearch.model_validate_json(llm_reply)
print(args.to)                  # Kolkata
print(args.model_dump())        # {'to': 'Kolkata', 'date': 'Friday'}
print(args.model_dump_json())   # {"to":"Kolkata","date":"Friday"}


# ---------- 4. Field: descriptions and limits ----------
class Booking(BaseModel):
    to: str = Field(description="Destination city")
    passengers: int = Field(1, ge=1, le=6, description="1 to 6 people")


print(Booking(to="Mumbai", passengers=2))   # to='Mumbai' passengers=2

try:
    Booking(to="Mumbai", passengers=10)
except ValidationError as e:
    print(e)            # passengers: Input should be less than or equal to 6
