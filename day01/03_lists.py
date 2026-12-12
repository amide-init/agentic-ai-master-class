# Day 1 - Part 3: Lists
# A list is an ordered collection. Agents keep lists of tools, steps, messages.

tools = ["web_search", "calculator", "weather"]

print(tools)
print(tools[0])          # first item -> index starts at 0
print(tools[-1])         # last item
print(len(tools))        # how many tools

tools.append("send_email")       # add at the end
print(tools)

tools.remove("weather")          # remove by value
print(tools)

print("calculator" in tools)     # check membership -> True

# Slicing: take a part of the list
print(tools[0:2])                # first two items

# Loop over a list
for tool in tools:
    print(f"- Agent can use: {tool}")

# Loop with a number
for i, tool in enumerate(tools, start=1):
    print(f"{i}. {tool}")

# Sorting
steps_taken = [3, 1, 4, 2]
print(sorted(steps_taken))
