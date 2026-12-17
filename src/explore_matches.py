
import json
from pathlib import Path

# Selected competition
COMPETITION_ID = 11
SEASON_ID = 42

# Dataset location
DATA_PATH = Path("data/raw/statsbomb/data")

# Match file location
match_file = (
    DATA_PATH
    / "matches"
    / str(COMPETITION_ID)
    / f"{SEASON_ID}.json"
)

# Verify file
if not match_file.exists():
    raise FileNotFoundError(
        f"Match file not found: {match_file}"
    )

# Load matches
with open(match_file, "r", encoding="utf-8") as file:
    matches = json.load(file)

print("COMPETITION: LA LIGA")
print("SEASON: 2019/2020")
print("COMPETITION ID:", COMPETITION_ID)
print("SEASON ID:", SEASON_ID)

print("\nTOTAL MATCHES:", len(matches))

print("\nMATCH DETAILS\n")

for match in matches:
    if match["match_id"] == 303596:
        print("\nMATCH SCORE")
        print("===========")
        print(match["home_team"]["home_team_name"])
        print(match["home_score"])
        print(match["away_team"]["away_team_name"])
        print(match["away_score"])