# Day 1 - Homework solution: My Profile Card
# Instructor solution - share it with students on Day 2, not on Day 1.
# Uses variables, a list, a dict and f-string alignment (:< and :^).

WIDTH = 44  # inner width of the card (between the | borders)

name = "Riya Sharma"
city = "Ranchi"
goal = "Build my first AI agent in 30 days"

skills = ["Python", "HTML", "Git"]

profile = {
    "Name": name,
    "City": city,
    "Skills": ", ".join(skills),
}

border = "+" + "-" * WIDTH + "+"

print(border)
print(f"|{'MY PROFILE CARD':^{WIDTH}}|")
print(border)
for label, value in profile.items():
    line = f"{label:<8}: {value}"
    print(f"| {line:<{WIDTH - 2}} |")
print(border)
print(f"| {'Goal: ' + goal:<{WIDTH - 2}} |")
print(border)
