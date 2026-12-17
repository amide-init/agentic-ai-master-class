# Lab 3 · Errors and logging — after "Logging: notes for you"
# Run: uv run 03_errors_logging.py
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("trainbuddy")

# DEBUG < INFO < WARNING < ERROR < CRITICAL
# ---------- Part A: try / except ----------
try:
    passengers = int("two")
except ValueError:
    print("Please send a number, like 2")

try:
    with open("missing.json") as f:
        data = f.read()
except FileNotFoundError:
    print("No memory yet — starting fresh")
    data = "[]"


# ---------- Part B: raise your own error ----------
def book_ticket(passengers: int) -> str:
    if passengers > 6:
        raise ValueError("Max 6 passengers per ticket")
    return f"Booked {passengers} seats"


for n in [2, 8]:
    try:
        print(book_ticket(n))
        log.info("Booked %s seats", n)
    except ValueError as e:
        print("Error:", e)
        log.error("Booking failed: %s", e)
    finally:
        print("Booking attempt done")

# LIVE: change level=logging.INFO to logging.WARNING — the INFO lines disappear
# level=logging.DEBUG    # development: see everything, including debug details
# level=logging.INFO     # normal: see what the app is doing
# level=logging.WARNING  # production: only problems, no routine noise