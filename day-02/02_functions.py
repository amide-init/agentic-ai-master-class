# Day 2 — Functions
# Run the file to see every output in order.


# ======================================================================
# Write once, use many times (functions)

def greet(name):              # name = parameter (placeholder)
    return f"Hello, {name}!"

message = greet("Riya")       # "Riya" = argument (real value)
print(message)  # Hello, Riya!

def add(a, b):
    return a + b

print(add(2, 3))  # 5

# ======================================================================
# Defaults, keywords and return

def greet(name, greeting="Hello"):   # greeting has a default value
    return f"{greeting}, {name}!"

print(greet("Riya"))                       # Hello, Riya!
print(greet("Aman", "Namaste"))            # Namaste, Aman!
print(greet(name="Sara", greeting="Hi"))   # Hi, Sara!   (keyword arguments)

# print vs return
def show(x):
    print(x)            # only SHOWS the value — returns nothing

result = show(5)  # prints 5
print(result)     # None

# ======================================================================
# In an agent: every tool is a function

def search_trains(to, date="tomorrow"):
    return f"Found 3 trains to {to} {date}"

print(search_trains("New Delhi"))        
# Found 3 trains to New Delhi tomorrow


print(search_trains("Indroe", date="Friday"))
# Found 3 trains to Indroe Friday
