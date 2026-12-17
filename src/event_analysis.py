
import json
import pandas as pd
from pathlib import Path

MATCH_ID = 303596

DATA_PATH = Path("data/raw/statsbomb/data")

event_file = DATA_PATH / "events" / f"{MATCH_ID}.json"

with open(event_file, "r", encoding="utf-8") as file:
    events = json.load(file)

# Extract event information
event_types = []

for event in events:
    event_types.append(
        event.get("type", {}).get("name")
    )

# Create DataFrame
df = pd.DataFrame({
    "event_type": event_types
})

# Count event types
event_summary = (
    df["event_type"]
    .value_counts()
    .reset_index()
)

event_summary.columns = [
    "Event Type",
    "Count"
]

print("\nFOOTBALL EVENT ANALYSIS")
print("========================")

print(event_summary.to_string(index=False))

print("\nTOTAL EVENTS:", len(df))
print("UNIQUE EVENT TYPES:", df["event_type"].nunique())

# Save analysis
event_summary.to_csv(
    "data/processed/event_summary.csv",
    index=False
)

print("\nEvent analysis saved successfully!")