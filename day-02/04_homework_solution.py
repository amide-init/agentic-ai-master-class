# Homework: mini tool runner (sample solution — share on Day 3)

import json

def get_weather(city):
    return f"It is 24°C and sunny in {city}"

def search_trains(to):
    return f"Found 3 trains to {to}"

tools = {"get_weather": get_weather, "search_trains": search_trains}

calls = [
    '{"tool": "get_weather", "args": {"city": "Ranchi"}}',
    '{"tool": "search_trains", "args": {"to": "Patna"}}',
    '{"tool": "order_pizza", "args": {}}',
]

for text in calls:
    call = json.loads(text)
    name = call["tool"]
    if name in tools:
        print(tools[name](**call["args"]))
    else:
        print(f"Unknown tool: {name}")
