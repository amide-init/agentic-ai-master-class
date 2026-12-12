# Day 2 — JSON and tools
# Run the file to see every output in order.

import json


# ======================================================================
# What is JSON? Python dict vs JSON text

agent = {                     # Python dict: True, None, data inside Python
    "name": "TrainBuddy",
    "online": True,
    "error": None,
    "tools": ["search"],
}

text = json.dumps(agent, indent=4)   # JSON text: true, null, always double quotes
print(text)
print(type(agent))   # <class 'dict'>
print(type(text))    # <class 'str'>  — JSON is just text

# ======================================================================
# In an agent: converting with dumps and loads

agent = {"name": "TrainBuddy", "job": "trains"}

text = json.dumps(agent)  # dict → JSON text
print(text)               # {"name": "TrainBuddy", "job": "trains"}

data = json.loads(text)   # JSON text → dict
print(data["name"])       # TrainBuddy

# ======================================================================
# Tell the LLM which tools exist
# The LLM never sees your Python code — only this description.

def search_trains(to, date="tomorrow"):
    return f"Found 3 trains to {to} {date}"

search_trains_tool = {
    "name": "search_trains",
    "description": "Find trains to a city",
    "parameters": {
        "to": "Destination city",
        "date": "Travel date (optional)",
    },
}

# This JSON text is what we would send to the LLM (Day 10: real JSON Schema format)
print(json.dumps(search_trains_tool, indent=4))

# ======================================================================
# The big idea: how an agent runs a tool

def search_trains(to):
    return f"Found 3 trains to {to}"

tools = {"search_trains": search_trains}     # name → function

llm_reply = '{"tool": "search_trains", "args": {"to": "Ranchi"}}'   # 1. LLM replies with JSON text
call = json.loads(llm_reply)                                        # 2. JSON → dict

result = tools[call["tool"]](**call["args"])   # 3. find the function  4. call it with the args
print(result)  # Found 3 trains to Ranchi

# **call["args"] unpacks the dict, so this is the same as: search_trains(to="Ranchi")
