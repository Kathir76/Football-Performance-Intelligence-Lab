
import json
from pathlib import Path

# Selected match
MATCH_ID = 303596

# Dataset location
DATA_PATH = Path("data/raw/statsbomb/data")

# Event file
event_file = DATA_PATH / "events" / f"{MATCH_ID}.json"

# Check file
if not event_file.exists():
    raise FileNotFoundError(f"File not found: {event_file}")

# Load event data
with open(event_file, "r", encoding="utf-8") as file:
    events = json.load(file)

print("MATCH ID:", MATCH_ID)
print("TOTAL EVENTS:", len(events))

print("\nFIRST 10 MATCH EVENTS\n")

for event in events[:10]:
    event_type = event.get("type", {}).get("name")
    player = event.get("player", {}).get("name")
    team = event.get("team", {}).get("name")
    minute = event.get("minute")

    print(
        "Minute:", minute,
        "| Team:", team,
        "| Player:", player,
        "| Event:", event_type
    )

print("\nEVENT DATA LOADED SUCCESSFULLY!")