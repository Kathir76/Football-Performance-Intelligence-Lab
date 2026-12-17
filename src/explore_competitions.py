
import json
from pathlib import Path

# Dataset location
DATA_PATH = Path("data/raw/statsbomb/data")

# Load competition information
file_path = DATA_PATH / "competitions.json"

with open(file_path, "r", encoding="utf-8") as file:
    competitions = json.load(file)

# Display dataset information
print("TOTAL COMPETITIONS:", len(competitions))
print("\nAVAILABLE FOOTBALL COMPETITIONS\n")

for item in competitions:
    print(
        "Competition:", item["competition_name"],
        "| Season:", item["season_name"],
        "| ID:", item["competition_id"],
        "| Season ID:", item["season_id"]
    )