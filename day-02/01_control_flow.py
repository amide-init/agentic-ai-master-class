# Day 2 — Control flow: if / for / while
# Run the file to see every output in order.


# ======================================================================
# Making decisions (if / elif / else)
# Python checks each condition top to bottom and runs only the FIRST one that is true.

marks = 72

if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Keep practising")

# Output: Grade B
# Try: change marks to 95, then 40, and predict the output before running.
# Comparison operators: ==  !=  >  <  >=  <=

# ======================================================================
# In an agent: decide which tool to use

user_msg = "book a train to Ranchi"

if "train" in user_msg:
    tool = "search_trains"
elif "weather" in user_msg:
    tool = "get_weather"
else:
    tool = "just_chat"

print(tool)  # search_trains
# Try: "weather in Delhi" -> get_weather, "hello" -> just_chat

# ======================================================================
# Repeating for each item (for loops)

fruits = ["apple", "mango", "banana"]

for fruit in fruits:      # fruit holds the current item
    print(fruit)
# apple, mango, banana

for n in range(1, 4):     # 1, 2, 3 — stops BEFORE 4
    print(n * 10)
# 10, 20, 30

# ======================================================================
# In an agent: loop over the agent's tools

tools = ["search_trains", "book_ticket"]

for tool in tools:
    print(f"- Agent can use: {tool}")

for i in range(3):
    print(f"Attempt {i + 1}")  # Attempt 1, 2, 3

# ======================================================================
# Repeating while a condition is true

count = 3

while count > 0:
    print(count)
    count -= 1        # same as: count = count - 1  (without this, it never stops!)

print("Go!")
# 3, 2, 1, Go!

# ======================================================================
# In an agent: the agent loop with a safety limit

step = 0
max_steps = 5
done = False

while not done and step < max_steps:
    step += 1
    print(f"Step {step}: think → act → observe")
    if step == 3:
        done = True  # task finished

print(f"Finished in {step} steps")
# Try: delete the "if step == 3" block — max_steps stops it at 5.
