
import json
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

EVENTS_FILE = Path("data/raw/statsbomb/data/events/303596.json")
OUTPUT_FILE = Path("data/processed/possession_analysis.csv")
SEQUENCE_OUTPUT = Path("data/processed/possession_sequences.csv")


# --------------------------------------------------
# TIMESTAMP CONVERSION
# --------------------------------------------------

def timestamp_to_seconds(timestamp):
    hours, minutes, seconds = timestamp.split(":")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


# --------------------------------------------------
# LOAD EVENTS
# --------------------------------------------------

with open(EVENTS_FILE, "r", encoding="utf-8") as file:
    events = json.load(file)

event_rows = []
period_end_times = {}

for index, event in enumerate(events):

    period = event.get("period")
    timestamp = event.get("timestamp")

    if period is None or not timestamp:
        continue

    seconds = timestamp_to_seconds(timestamp)

    period_end_times[period] = max(
        period_end_times.get(period, 0),
        seconds
    )

    team = event.get("possession_team")
    possession_id = event.get("possession")

    if not team or possession_id is None:
        continue

    event_rows.append({
        "Event_Index": index,
        "Team": team.get("name"),
        "Possession_ID": possession_id,
        "Period": period,
        "Timestamp": seconds
    })


# --------------------------------------------------
# CREATE EVENT DATAFRAME
# --------------------------------------------------

df = pd.DataFrame(event_rows)

if df.empty:
    raise ValueError("No possession events found.")

df = df.sort_values(
    ["Period", "Timestamp", "Event_Index"]
).reset_index(drop=True)


# --------------------------------------------------
# IDENTIFY POSSESSION SEQUENCES
# --------------------------------------------------

previous_team = df.groupby("Period")["Team"].shift(1)
previous_id = df.groupby("Period")["Possession_ID"].shift(1)

new_sequence = (
    (df["Team"] != previous_team)
    | (df["Possession_ID"] != previous_id)
)

new_sequence.iloc[0] = True

df["Sequence_Number"] = (
    new_sequence.groupby(df["Period"]).cumsum()
)

sequence_summary = (
    df.groupby(
        ["Period", "Sequence_Number"],
        sort=False
    )
    .agg(
        Team=("Team", "first"),
        Possession_ID=("Possession_ID", "first"),
        Start_Time=("Timestamp", "first"),
        Event_Count=("Event_Index", "count")
    )
    .reset_index()
)


# --------------------------------------------------
# CALCULATE SEQUENCE DURATIONS
# --------------------------------------------------

sequence_summary["Next_Start_Time"] = (
    sequence_summary.groupby("Period")["Start_Time"].shift(-1)
)

sequence_summary["Period_End_Time"] = (
    sequence_summary["Period"].map(period_end_times)
)

sequence_summary["End_Time"] = (
    sequence_summary["Next_Start_Time"]
    .fillna(sequence_summary["Period_End_Time"])
)

# First sequence in each period begins at 0
first_sequence = (
    sequence_summary.groupby("Period").cumcount() == 0
)

sequence_summary.loc[first_sequence, "Start_Time"] = 0

sequence_summary["Possession_Duration"] = (
    sequence_summary["End_Time"]
    - sequence_summary["Start_Time"]
).clip(lower=0)


# --------------------------------------------------
# EXPORT SEQUENCE DETAILS
# --------------------------------------------------

SEQUENCE_OUTPUT.parent.mkdir(parents=True, exist_ok=True)

sequence_summary.to_csv(
    SEQUENCE_OUTPUT,
    index=False
)


# --------------------------------------------------
# TEAM-LEVEL SUMMARY
# --------------------------------------------------

team_summary = (
    sequence_summary.groupby("Team")
    .agg(
        Possession_Sequences=("Sequence_Number", "count"),
        Estimated_Possession_Seconds=("Possession_Duration", "sum"),
        Total_Possession_Events=("Event_Count", "sum")
    )
    .reset_index()
)

total_duration = team_summary[
    "Estimated_Possession_Seconds"
].sum()

if total_duration > 0:
    team_summary["Estimated_Possession_Percentage"] = (
        team_summary["Estimated_Possession_Seconds"]
        / total_duration * 100
    ).round(2)
else:
    team_summary["Estimated_Possession_Percentage"] = 0

team_summary["Estimated_Possession_Minutes"] = (
    team_summary["Estimated_Possession_Seconds"] / 60
).round(2)


# --------------------------------------------------
# EXPORT TEAM SUMMARY
# --------------------------------------------------

team_summary.to_csv(
    OUTPUT_FILE,
    index=False
)


# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

print("=" * 70)
print("POSSESSION SEQUENCE DURATION ANALYSIS")
print("=" * 70)

print("\nTEAM POSSESSION SUMMARY")
print(team_summary.to_string(index=False))

print("\nPERIOD DURATION CHECK")

for period, end_time in sorted(period_end_times.items()):
    print(
        f"Period {period}: "
        f"{end_time:.2f} seconds "
        f"({end_time / 60:.2f} minutes)"
    )

print("\nTOTAL ESTIMATED MATCH DURATION:")
print(round(total_duration, 2), "seconds")
print(round(total_duration / 60, 2), "minutes")

print(
    "\nTOTAL POSSESSION SHARE:",
    round(team_summary["Estimated_Possession_Percentage"].sum(), 2),
    "%"
)

print("\nExported files:")
print(OUTPUT_FILE)
print(SEQUENCE_OUTPUT)

print("\nNOTE:")
print("Durations are estimated from possession sequence boundaries.")
print("Intervals between successive possession starts are assigned")
print("to the preceding possession. These are not official possession")
print("statistics and may include stoppages or transition time.")
