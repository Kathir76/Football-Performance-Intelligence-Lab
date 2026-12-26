
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# ---------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Football Performance Intelligence Lab",
    page_icon="⚽",
    layout="wide"
)

DATA_DIR = Path("data/processed")
EXPORT_DIR = Path("data/exports")

# ---------------------------------------
# 2. LOAD DATABASE DATA
# ---------------------------------------

conn = sqlite3.connect("database/football_analytics.db")

match_data = pd.read_sql_query(
    "SELECT * FROM match_summary", conn
)

event_data = pd.read_sql_query(
    "SELECT * FROM event_summary", conn
)

passing_data = pd.read_sql_query(
    "SELECT * FROM passing_accuracy", conn
)

conn.close()

# ---------------------------------------
# 3. LOAD TACTICAL DATA
# ---------------------------------------

def load_csv(filename):
    file_path = DATA_DIR / filename

    if file_path.exists():
        return pd.read_csv(file_path)

    return pd.DataFrame()


possession_data = load_csv("possession_analysis.csv")
progression_data = load_csv("ball_progression.csv")
formation_data = load_csv("team_formation.csv")
player_position_data = load_csv("player_positions.csv")

# ---------------------------------------
# 4. SIDEBAR NAVIGATION
# ---------------------------------------

st.sidebar.title("⚽ Football Analytics")

page = st.sidebar.radio(
    "Navigate",
    [
        "Match Overview",
        "Team Performance",
        "Match Insights",
        "Tactical Analysis"
    ]
)

# ---------------------------------------
# 5. DASHBOARD HEADER
# ---------------------------------------

st.title("Football Performance Intelligence Lab")

st.write(
    "Analyze football matches, team performance, "
    "player statistics and tactical insights."
)

st.divider()

# ---------------------------------------
# 6. MATCH OVERVIEW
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
# 7. TEAM PERFORMANCE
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

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric("Total Passes", int(team_row["Passes"]))
    metric2.metric("Total Shots", int(team_row["Shots"]))
    metric3.metric("Goals", int(team_row["Goals"]))

    metric4.metric(
        "Passing Accuracy",
        f"{team_passing['Passing_Accuracy']:.2f}%"
    )

    st.divider()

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
        f"{barcelona['Passing_Accuracy']:.2f}% accuracy"
    )

    team2.write(
        f"Real Madrid: {real_madrid['Total_Passes']} passes | "
        f"{real_madrid['Completed_Passes']} completed | "
        f"{real_madrid['Passing_Accuracy']:.2f}% accuracy"
    )

    st.bar_chart(
        passing_data,
        x="Team",
        y="Passing_Accuracy"
    )

    st.divider()

    st.subheader("Shooting Performance")

    shooting_data = match_data[["Team", "Shots"]]

    st.bar_chart(
        shooting_data,
        x="Team",
        y="Shots"
    )

# ---------------------------------------
# 8. MATCH INSIGHTS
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

    if real_madrid_row["Shots"] > barcelona_row["Shots"]:
        st.write(
            f"Real Madrid attempted more shots: "
            f"{int(real_madrid_row['Shots'])} compared to "
            f"Barcelona's {int(barcelona_row['Shots'])}."
        )

    elif barcelona_row["Shots"] > real_madrid_row["Shots"]:
        st.write(
            f"Barcelona attempted more shots: "
            f"{int(barcelona_row['Shots'])} compared to "
            f"Real Madrid's {int(real_madrid_row['Shots'])}."
        )

    else:
        st.write("Both teams attempted the same number of shots.")

    if barcelona["Passing_Accuracy"] > real_madrid["Passing_Accuracy"]:
        st.write(
            f"Barcelona had better passing accuracy "
            f"({barcelona['Passing_Accuracy']:.2f}%) compared to "
            f"Real Madrid ({real_madrid['Passing_Accuracy']:.2f}%)."
        )

    elif real_madrid["Passing_Accuracy"] > barcelona["Passing_Accuracy"]:
        st.write(
            f"Real Madrid had better passing accuracy "
            f"({real_madrid['Passing_Accuracy']:.2f}%) compared to "
            f"Barcelona ({barcelona['Passing_Accuracy']:.2f}%)."
        )

    else:
        st.write("Both teams had equal passing accuracy.")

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

# ---------------------------------------
# 9. TACTICAL ANALYSIS
# ---------------------------------------

elif page == "Tactical Analysis":

    st.header("Advanced Tactical Analysis")

    st.write(
        "Explore possession estimates, player ball movement, "
        "passing networks, player positioning and formations."
    )

    # -----------------------------------
    # POSSESSION ANALYSIS
    # -----------------------------------

    st.subheader("1. Team Possession Analysis")

    if not possession_data.empty:

        possession_chart = possession_data[
            ["Team", "Estimated_Possession_Percentage"]
        ]

        st.bar_chart(
            possession_chart,
            x="Team",
            y="Estimated_Possession_Percentage"
        )

        st.dataframe(
            possession_data,
            use_container_width=True,
            hide_index=True
        )

        st.warning(
            "Possession percentages are sequence-boundary estimates, "
            "not official time-based possession statistics."
        )

    else:
        st.info("Possession dataset not found.")

    st.divider()

    # -----------------------------------
    # BALL PROGRESSION
    # -----------------------------------

    st.subheader("2. Player Ball Movement Analysis")

    if not progression_data.empty:

        player_movement = (
            progression_data.groupby(["Team", "Player"])
            ["Total_Forward_Distance"]
            .sum()
            .reset_index()
            .sort_values(
                "Total_Forward_Distance",
                ascending=False
            )
            .head(10)
        )

        st.bar_chart(
            player_movement,
            x="Player",
            y="Total_Forward_Distance"
        )

        selected_team = st.selectbox(
            "Filter Ball Movement by Team",
            ["All Teams", "Barcelona", "Real Madrid"],
            key="progression_team"
        )

        if selected_team != "All Teams":
            filtered_progression = progression_data[
                progression_data["Team"] == selected_team
            ]
        else:
            filtered_progression = progression_data

        st.dataframe(
            filtered_progression,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "This metric measures positive X-coordinate movement, "
            "not verified attacking-direction-aware progression."
        )

    else:
        st.info("Ball progression dataset not found.")

    st.divider()

    # -----------------------------------
    # PASSING NETWORK
    # -----------------------------------

    st.subheader("3. Team Passing Networks")

    col1, col2 = st.columns(2)

    with col1:

        st.write("Barcelona Passing Network")

        image_path = EXPORT_DIR / "barcelona_passing_network.png"

        if image_path.exists():
            st.image(
                str(image_path),
                use_container_width=True
            )
        else:
            st.info("Barcelona passing network image not found.")

    with col2:

        st.write("Real Madrid Passing Network")

        image_path = EXPORT_DIR / "real_madrid_passing_network.png"

        if image_path.exists():
            st.image(
                str(image_path),
                use_container_width=True
            )
        else:
            st.info("Real Madrid passing network image not found.")

    st.divider()

    # -----------------------------------
    # PLAYER POSITIONING
    # -----------------------------------

    st.subheader("4. Player Positioning Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.write("Barcelona Player Positions")

        image_path = EXPORT_DIR / "barcelona_player_positions.png"

        if image_path.exists():
            st.image(
                str(image_path),
                use_container_width=True
            )
        else:
            st.info("Barcelona positioning image not found.")

    with col2:

        st.write("Real Madrid Player Positions")

        image_path = EXPORT_DIR / "real_madrid_player_positions.png"

        if image_path.exists():
            st.image(
                str(image_path),
                use_container_width=True
            )
        else:
            st.info("Real Madrid positioning image not found.")

    if not player_position_data.empty:
        st.subheader("Player Position Data")

        st.dataframe(
            player_position_data,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # -----------------------------------
    # FORMATION ANALYSIS
    # -----------------------------------

    st.subheader("5. Team Formation Analysis")

    if not formation_data.empty:

        st.dataframe(
            formation_data,
            use_container_width=True,
            hide_index=True
        )

        formation_summary = (
            formation_data.groupby(
                ["Team", "Formation"]
            )
            .size()
            .reset_index(name="Starting Players")
        )

        st.write("Formation Summary")

        st.dataframe(
            formation_summary,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Formation dataset not found.")

    st.success(
        "Advanced tactical analysis dashboard loaded."
    )
