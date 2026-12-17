# Lab 1 · Files — after "Save agent memory as JSON"
# Run: uv run 01_files.py
import json


# ---------- Part A: write, append and read a text file ----------
with open("notes.txt", "w") as f:           # "w" = write (new file, or replace)
    f.write("Trip to Kolkata on Friday\n")

with open("notes.txt", "a") as f:           # "a" = append (add to the end)
    f.write("Book Rajdhani Express\n")

with open("notes.txt") as f:                # "r" = read (the default)
    print(f.read())

# LIVE: change "a" to "w" in the second block — what happens to line 1?


# ---------- Part B: save and load agent memory as JSON ----------
history = [
    {"role": "user", "content": "Trains to Kolkata?"},
    {"role": "assistant", "content": "Found 3 trains"},
]

with open("memory.json", "w") as f:
    json.dump(history, f, indent=2)         # save: Python → JSON file

with open("memory.json") as f:
    saved = json.load(f)                    # load: JSON file → Python

print(len(saved), "messages")               # 2 messages
print(saved[0]["content"])                  # Trains to Kolkata?

# LIVE: open memory.json in VS Code to see what was saved
