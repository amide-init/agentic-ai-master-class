# Day 1 - Part 1: Variables and data types
# Story: we are describing an AI agent using Python variables.

agent_name = "StudyBuddy"      # str   -> text
version = 1                    # int   -> whole number
temperature = 0.7              # float -> decimal (LLM creativity setting!)
is_online = True               # bool  -> True / False
last_error = None              # None  -> "nothing yet"

print(agent_name, version, temperature, is_online, last_error)

# type() tells us what kind of data a variable holds
print(type(agent_name))
print(type(version))
print(type(temperature))
print(type(is_online))
print(type(last_error))

# Variables can change (that's why they're called variables)
version = version + 1
print("New version:", version)

# Type conversion - very common when reading user input or JSON
max_steps = int("5")           # text "5" -> number 5
print(max_steps * 2)           # 10, not "55"
print(str(temperature) + " is the temperature")
