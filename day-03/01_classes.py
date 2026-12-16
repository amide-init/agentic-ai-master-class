# Lab 1 · Classes — after "A class is a blueprint" and "An agent is an object"
# Run: uv run 01_classes.py


# ---------- Part A: a class is a blueprint ----------
class Student:
    def __init__(self, name, city):
        self.name = name
        self.city = city

    def greet(self):
        return f"Hi, I'm {self.name} from {self.city}"


riya = Student("Riya", "Kolkata")
amit = Student("Amit", "Mumbai")

print(riya.greet())   # Hi, I'm Riya from Kolkata
print(amit.city)      # Mumbai

# LIVE: add a third student from New Delhi and greet them
# neha = Student("Neha", "New Delhi")
# print(neha.greet())


# ---------- Part B: an agent is an object ----------
class Agent:
    def __init__(self, name):
        self.name = name
        self.tools = {}

    def add_tool(self, func):
        self.tools[func.__name__] = func   # stored by the function's own name

    def run(self, tool, **args):
        if tool not in self.tools:
            return f"Unknown tool: {tool}"
        return self.tools[tool](**args)


def search_trains(to):
    return f"Found 3 trains to {to}"


def get_weather(city):
    return f"It is 31°C and sunny in {city}"


bot = Agent("TrainBuddy")
bot.add_tool(search_trains)

print(bot.name, "has tools:", list(bot.tools))      # TrainBuddy has tools: ['search_trains']
print(bot.run("search_trains", to="Kolkata"))       # Found 3 trains to Kolkata
print(bot.run("order_pizza"))                       # Unknown tool: order_pizza

# LIVE: one blueprint, many agents
weather_bot = Agent("WeatherBuddy")
weather_bot.add_tool(get_weather)
print(weather_bot.run("get_weather", city="New Delhi"))   # It is 31°C and sunny in New Delhi
