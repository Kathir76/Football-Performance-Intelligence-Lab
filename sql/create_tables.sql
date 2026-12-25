CREATE TABLE IF NOT EXISTS match_summary (
    Team TEXT PRIMARY KEY,
    Total_Events INTEGER,
    Passes INTEGER,
    Shots INTEGER,
    Goals INTEGER
);
CREATE TABLE IF NOT EXISTS event_summary (
    "Event Type" TEXT PRIMARY KEY,
    Count INTEGER
);
CREATE TABLE IF NOT EXISTS passing_accuracy (
    Team TEXT PRIMARY KEY,
    Total_Passes INTEGER,
    Completed_Passes INTEGER,
    Passing_Accuracy REAL
);