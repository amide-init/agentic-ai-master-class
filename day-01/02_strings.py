# Day 1 - Part 2: Strings and f-strings
# Prompts for LLMs are just strings - so strings are your #1 tool.

agent_name = "StudyBuddy"
user_name = "Riya"
topic = "python lists"

# f-strings: put variables inside { }
greeting = f"Hi {user_name}, I am {agent_name}. Let's learn {topic}!"
print(greeting)

# Useful string methods
print(topic.upper())              # PYTHON LISTS
print(topic.title())              # Python Lists
print(len(topic))                 # number of characters
print("python" in topic)          # True - checking if text contains a word
print("  hello  ".strip())        # removes extra spaces (great for user input)
print(topic.replace("lists", "dicts"))

# Multi-line strings - this is what a real system prompt looks like
system_prompt = f"""You are {agent_name}, a friendly tutor.
Explain {topic} to a beginner in simple English.
Use one short example."""
print(system_prompt)

# f-string formatting tricks
cost = 0.0034567
print(f"API cost: ${cost:.4f}")   # 4 decimal places
print(f"{'Agent':<10}|{'Status':>8}")
print(f"{agent_name:<10}|{'online':>8}")
