
import streamlit as st
import pandas as pd
import sqlite3

# ---------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Football Performance Intelligence Lab",
    page_icon="⚽",
    layout="wide"
)

# ---------------------------------------
# 2. LOAD PROCESSED DATASETS
# ---------------------------------------

# Connect to SQLite database
conn = sqlite3.connect("database/football_analytics.db")

# Load datasets from SQLite
match_data = pd.read_sql_query(
    "SELECT * FROM match_summary", conn
)

event_data = pd.read_sql_query(
    'SELECT * FROM event_summary', conn
)

passing_data = pd.read_sql_query(
    "SELECT * FROM passing_accuracy", conn
)

# Close database connection
conn.close()

# ---------------------------------------
# 3. SIDEBAR NAVIGATION
# ---------------------------------------

st.sidebar.title("⚽ Football Analytics")

page = st.sidebar.radio(
    "Navigate",
    ["Match Overview", "Team Performance", "Match Insights"]
)

# ---------------------------------------
# 4. DASHBOARD HEADER
# ---------------------------------------

st.title("Football Performance Intelligence Lab")

st.write(
    "Analyze football matches, team performance, "
    "passing accuracy, and shooting statistics."
)

st.divider()

# ---------------------------------------
# 5. MATCH OVERVIEW
# ---------------------------------------

if page == "Match Overview":

    st.header("Match Overview")

    st.write(
        "Barcelona vs Real Madrid | "
        "18 December 2019 | La Liga"
    )

    barcelona_row = match_data[
        match_data["Team"] == "Barcelona"
    ].iloc[0]

    real_madrid_row = match_data[
        match_data["Team"] == "Real Madrid"
    ].iloc[0]

    st.info(
        f"Final Score: Barcelona "
        f"{int(barcelona_row['Goals'])} - "
        f"{int(real_madrid_row['Goals'])} Real Madrid"
    )

    # Match KPI Metrics

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Match Events",
        f"{match_data['Total_Events'].sum():,}"
    )

    col2.metric(
        "Total Passes",
        f"{match_data['Passes'].sum():,}"
    )

    col3.metric(
        "Total Shots",
        f"{match_data['Shots'].sum():,}"
    )

    col4.metric(
        "Total Goals",
        int(match_data["Goals"].sum())
    )

# ---------------------------------------
# 6. TEAM PERFORMANCE
# ---------------------------------------

elif page == "Team Performance":

    st.header("Team Performance Analysis")

    selected_team = st.selectbox(
        "Select Team",
        ["Barcelona", "Real Madrid"]
    )

    team_row = match_data[
        match_data["Team"] == selected_team
    ].iloc[0]

    team_passing = passing_data[
        passing_data["Team"] == selected_team
    ].iloc[0]

    st.subheader(
        f"{selected_team} - Performance Statistics"
    )

    # Team KPI Metrics

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric(
        "Total Passes",
        int(team_row["Passes"])
    )

    metric2.metric(
        "Total Shots",
        int(team_row["Shots"])
    )

    metric3.metric(
        "Goals",
        int(team_row["Goals"])
    )

    metric4.metric(
        "Passing Accuracy",
        f"{team_passing['Passing_Accuracy']:.2f}%"
    )

    st.divider()

    # Passing Performance

    st.subheader("Passing Performance")

    team1, team2 = st.columns(2)

    barcelona = passing_data[
        passing_data["Team"] == "Barcelona"
    ].iloc[0]

    real_madrid = passing_data[
        passing_data["Team"] == "Real Madrid"
    ].iloc[0]

    team1.write(
        f"Barcelona: {barcelona['Total_Passes']} passes | "
        f"{barcelona['Completed_Passes']} completed | "
        f"{barcelona['Passing_Accuracy']:.2f}% passing accuracy"
    )

    team2.write(
        f"Real Madrid: {real_madrid['Total_Passes']} passes | "
        f"{real_madrid['Completed_Passes']} completed | "
        f"{real_madrid['Passing_Accuracy']:.2f}% passing accuracy"
    )

    st.bar_chart(
        passing_data,
        x="Team",
        y="Passing_Accuracy"
    )

    st.divider()

    # Shooting Performance

    st.subheader("Shooting Performance")

    shooting_data = match_data[["Team", "Shots"]]

    st.bar_chart(
        shooting_data,
        x="Team",
        y="Shots"
    )

# ---------------------------------------
# 7. MATCH INSIGHTS
# ---------------------------------------

elif page == "Match Insights":

    st.header("Match Insights")

    barcelona_row = match_data[
        match_data["Team"] == "Barcelona"
    ].iloc[0]

    real_madrid_row = match_data[
        match_data["Team"] == "Real Madrid"
    ].iloc[0]

    barcelona = passing_data[
        passing_data["Team"] == "Barcelona"
    ].iloc[0]

    real_madrid = passing_data[
        passing_data["Team"] == "Real Madrid"
    ].iloc[0]

    # Shooting Insight

    if real_madrid_row["Shots"] > barcelona_row["Shots"]:

        st.write(
            f"Real Madrid attempted more shots than Barcelona, "
            f"with {int(real_madrid_row['Shots'])} shots compared "
            f"to Barcelona's {int(barcelona_row['Shots'])}."
        )

    elif barcelona_row["Shots"] > real_madrid_row["Shots"]:

        st.write(
            f"Barcelona attempted more shots than Real Madrid, "
            f"with {int(barcelona_row['Shots'])} shots compared "
            f"to Real Madrid's {int(real_madrid_row['Shots'])}."
        )

    else:

        st.write("Both teams attempted the same number of shots.")

    # Passing Accuracy Insight

    if barcelona["Passing_Accuracy"] > real_madrid["Passing_Accuracy"]:

        st.write(
            f"Barcelona had better passing accuracy "
            f"({barcelona['Passing_Accuracy']:.2f}%) compared "
            f"to Real Madrid ({real_madrid['Passing_Accuracy']:.2f}%)."
        )

    elif real_madrid["Passing_Accuracy"] > barcelona["Passing_Accuracy"]:

        st.write(
            f"Real Madrid had better passing accuracy "
            f"({real_madrid['Passing_Accuracy']:.2f}%) compared "
            f"to Barcelona ({barcelona['Passing_Accuracy']:.2f}%)."
        )

    else:

        st.write("Both teams had equal passing accuracy.")

    # Match Result Insight

    st.write(
        f"The match ended {int(barcelona_row['Goals'])}-"
        f"{int(real_madrid_row['Goals'])}."
    )

    st.divider()

    st.subheader("Match Summary")

    summary_col1, summary_col2 = st.columns(2)

    summary_col1.metric(
        "Barcelona Shots",
        int(barcelona_row["Shots"])
    )

    summary_col2.metric(
        "Real Madrid Shots",
        int(real_madrid_row["Shots"])
    )
