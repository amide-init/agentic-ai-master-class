# Day 1 - Part 4: Dictionaries
# A dict stores key -> value pairs. LLM APIs send and receive data shaped like this.

agent = {
    "name": "StudyBuddy",
    "model": "gemini-flash",
    "temperature": 0.7,
    "tools": ["web_search", "calculator"],
}

print(agent["name"])                 # read a value by key
print(agent.get("memory", "none"))   # safe read with a default

agent["memory"] = True               # add a new key
agent["temperature"] = 0.2           # update a value
print(agent)

# Loop over keys and values
for key, value in agent.items():
    print(f"{key}: {value}")

# BIG IDEA: a chat with an LLM is a LIST of DICTS
messages = [
    {"role": "system", "content": "You are a helpful tutor."},
    {"role": "user", "content": "What is a Python list?"},
]

# The assistant replies -> we append its message
messages.append({"role": "assistant", "content": "A list is an ordered collection of items."})
messages.append({"role": "user", "content": "Give me an example."})

for msg in messages:
    print(f"[{msg['role']}] {msg['content']}")

print(f"Total messages in memory: {len(messages)}")
# On Day 7, this exact `messages` list is what we send to a real LLM API.
