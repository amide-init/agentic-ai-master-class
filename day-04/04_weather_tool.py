# Lab 4 · A real tool: get_weather — after "A tool that talks to the internet"
# Setup (once): uv add httpx
# Run: uv run 04_weather_tool.py   (needs internet)
import json
import logging

import httpx

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("weather")
logging.getLogger("httpx").setLevel(logging.WARNING)   # hide httpx's own request logs

URL = "https://api.open-meteo.com/v1/forecast"      # free, no API key needed
CITIES = {"Kolkata": (22.57, 88.36), "Mumbai": (19.08, 72.88), "New Delhi": (28.61, 77.21)}


def get_weather(city: str) -> str:
    """Get the current temperature for an Indian metro city."""
    if city not in CITIES:
        log.warning("Unknown city: %s", city)
        return f"Error: unknown city {city}"
    lat, lon = CITIES[city]
    try:
        r = httpx.get(URL, params={"latitude": lat, "longitude": lon,
                                   "current": "temperature_2m"}, timeout=10)
        r.raise_for_status()
    except httpx.HTTPError as e:
        log.error("Weather API failed: %s", e)
        return "Error: weather service unavailable"
    temp = r.json()["current"]["temperature_2m"]
    log.info("Weather for %s: %s°C", city, temp)
    return f"It is {temp}°C in {city}"


results = {}
for city in ["Kolkata", "Mumbai", "New Delhi", "Goa"]:
    results[city] = get_weather(city)
    print(results[city])

with open("weather.json", "w") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)   # keep °C readable
print("Saved to weather.json")

# LIVE: turn off Wi-Fi and run again — every city returns the error text, no crash
