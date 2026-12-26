
import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# =========================================
# 1. PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Football Performance Intelligence Lab",
    page_icon="⚽",
    layout="wide"
)

DATA_DIR = Path("data/processed")
EXPORT_DIR = Path("data/exports")
DB_PATH = Path("database/football_analytics.db")

# =========================================
# 2. DATA LOADING
# =========================================

def load_csv(filename):
    path = DATA_DIR / filename

    if path.exists():
        return pd.read_csv(path)

    return pd.DataFrame()

def load_database():
    if not DB_PATH.exists():
        st.error("Football analytics database not found.")
        st.stop()

    with sqlite3.connect(DB_PATH) as conn:
        match = pd.read_sql_query(
            "SELECT * FROM match_summary", conn
        )
        events = pd.read_sql_query(
            "SELECT * FROM event_summary", conn
        )
        passing = pd.read_sql_query(
            "SELECT * FROM passing_accuracy", conn
        )

    return match, events, passing

match_data, event_data, passing_data = load_database()

possession_data = load_csv("possession_analysis.csv")
progression_data = load_csv("ball_progression.csv")
formation_data = load_csv("team_formation.csv")
player_position_data = load_csv("player_positions.csv")

player_rating_data = load_csv(
    "player_performance_rating.csv"
)

player_xg_data = load_csv(
    "player_xg_analysis.csv"
)

team_xg_data = load_csv(
    "team_xg_analysis.csv"
)

shot_quality_data = load_csv(
    "shot_quality_analysis.csv"
)

# =========================================
# 3. SIDEBAR NAVIGATION
# =========================================

st.sidebar.title("⚽ Football Analytics")

page = st.sidebar.radio(
    "Navigate",
    [
        "Match Overview",
        "Team Performance",
        "Match Insights",
        "Tactical Analysis",
        "Player Intelligence"
    ]
)

# =========================================
# 4. DASHBOARD HEADER
# =========================================

st.title("Football Performance Intelligence Lab")

st.write(
    "Analyze football matches, team performance, "
    "player statistics and tactical insights."
)

st.divider()

# =========================================
# 5. MATCH OVERVIEW
# =========================================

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

# =========================================
# 6. TEAM PERFORMANCE
# =========================================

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

# =========================================
# 7. MATCH INSIGHTS
# =========================================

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

# =========================================
# 8. TACTICAL ANALYSIS
# =========================================

elif page == "Tactical Analysis":

    st.header("Advanced Tactical Analysis")

    st.write(
        "Explore possession estimates, player ball movement, "
        "passing networks, player positioning and formations."
    )

    # -------------------------------------
    # POSSESSION
    # -------------------------------------

    st.subheader("1. Team Possession Analysis")

    if not possession_data.empty:

        st.bar_chart(
            possession_data,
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

    # -------------------------------------
    # BALL MOVEMENT
    # -------------------------------------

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

    # -------------------------------------
    # PASSING NETWORK
    # -------------------------------------

    st.subheader("3. Team Passing Networks")

    col1, col2 = st.columns(2)

    with col1:

        st.write("Barcelona Passing Network")

        image_path = EXPORT_DIR / "barcelona_passing_network.png"

        if image_path.exists():
            st.image(str(image_path), use_container_width=True)
        else:
            st.info("Barcelona passing network image not found.")

    with col2:

        st.write("Real Madrid Passing Network")

        image_path = EXPORT_DIR / "real_madrid_passing_network.png"

        if image_path.exists():
            st.image(str(image_path), use_container_width=True)
        else:
            st.info("Real Madrid passing network image not found.")

    st.divider()

    # -------------------------------------
    # PLAYER POSITIONING
    # -------------------------------------

    st.subheader("4. Player Positioning Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.write("Barcelona Player Positions")

        image_path = EXPORT_DIR / "barcelona_player_positions.png"

        if image_path.exists():
            st.image(str(image_path), use_container_width=True)
        else:
            st.info("Barcelona positioning image not found.")

    with col2:

        st.write("Real Madrid Player Positions")

        image_path = EXPORT_DIR / "real_madrid_player_positions.png"

        if image_path.exists():
            st.image(str(image_path), use_container_width=True)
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

    # -------------------------------------
    # FORMATION
    # -------------------------------------

    st.subheader("5. Team Formation Analysis")

    if not formation_data.empty:

        st.dataframe(
            formation_data,
            use_container_width=True,
            hide_index=True
        )

        formation_summary = (
            formation_data.groupby(["Team", "Formation"])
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

# =========================================
# 9. PLAYER INTELLIGENCE
# =========================================

elif page == "Player Intelligence":

    st.header("Player Intelligence Centre")

    st.write(
        "Explore player ratings, compare individual performances "
        "and analyze expected goals."
    )

    if player_rating_data.empty:

        st.error(
            "Player rating dataset not found. "
            "Run src/player_rating.py first."
        )
        st.stop()

    # -------------------------------------
    # PLAYER LEADERBOARD
    # -------------------------------------

    st.subheader("1. Player Performance Leaderboard")

    col1, col2 = st.columns(2)

    with col1:
        team_filter = st.selectbox(
            "Filter by Team",
            ["All Teams", "Barcelona", "Real Madrid"],
            key="leaderboard_team"
        )

    with col2:
        level_filter = st.selectbox(
            "Filter by Performance Level",
            ["All Levels", "Excellent", "Very Good",
             "Good", "Average", "Developing"],
            key="leaderboard_level"
        )

    leaderboard = player_rating_data.copy()

    if team_filter != "All Teams":
        leaderboard = leaderboard[
            leaderboard["Team"] == team_filter
        ]

    if level_filter != "All Levels":
        leaderboard = leaderboard[
            leaderboard["Performance_Level"] == level_filter
        ]

    leaderboard = leaderboard.sort_values(
        "Overall_Rating",
        ascending=False
    )

    leaderboard_columns = [
        "Overall_Rank",
        "Player",
        "Team",
        "Overall_Rating",
        "Performance_Level",
        "Total_Passes",
        "Passing_Accuracy",
        "Total_xG"
    ]

    st.dataframe(
        leaderboard[leaderboard_columns],
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # -------------------------------------
    # PLAYER COMPARISON
    # -------------------------------------

    st.subheader("2. Player vs Player Comparison")

    player_names = sorted(
        player_rating_data["Player"].dropna().unique().tolist()
    )

    col1, col2 = st.columns(2)

    with col1:
        player1_name = st.selectbox(
            "Select Player 1",
            player_names,
            index=player_names.index("Carlos Henrique Casimiro")
            if "Carlos Henrique Casimiro" in player_names else 0,
            key="compare_player1"
        )

    with col2:
        player2_options = [
            name for name in player_names
            if name != player1_name
        ]

        default_player2 = (
            "Frenkie de Jong"
            if "Frenkie de Jong" in player2_options
            else player2_options[0]
        )

        player2_name = st.selectbox(
            "Select Player 2",
            player2_options,
            index=player2_options.index(default_player2),
            key="compare_player2"
        )

    p1 = player_rating_data[
        player_rating_data["Player"] == player1_name
    ].iloc[0]

    p2 = player_rating_data[
        player_rating_data["Player"] == player2_name
    ].iloc[0]

    # -------------------------------------
    # COMPARISON METRICS
    # -------------------------------------

    st.write(
        f"**{p1['Player']} ({p1['Team']})** vs "
        f"**{p2['Player']} ({p2['Team']})**"
    )

    comparison_metrics = [
        ("Overall Rating", "Overall_Rating", "{:.2f}"),
        ("Total Events", "Total_Events", "{:.0f}"),
        ("Total Passes", "Total_Passes", "{:.0f}"),
        ("Passing Accuracy", "Passing_Accuracy", "{:.2f}%"),
        ("Total Shots", "Total_Shots", "{:.0f}"),
        ("Shots On Target", "Shots_On_Target", "{:.0f}"),
        ("Total xG", "Total_xG", "{:.3f}"),
        ("Average xG", "Average_xG", "{:.3f}")
    ]

    comparison_rows = []

    for label, column, number_format in comparison_metrics:

        value1 = float(p1[column])
        value2 = float(p2[column])

        comparison_rows.append({
            "Metric": label,
            player1_name: number_format.format(value1),
            player2_name: number_format.format(value2),
            "Difference (P1 - P2)": round(value1 - value2, 3)
        })

    comparison_table = pd.DataFrame(comparison_rows)

    st.dataframe(
        comparison_table,
        use_container_width=True,
        hide_index=True
    )

    # -------------------------------------
    # RADAR CHART
    # -------------------------------------

    st.subheader("3. Player Performance Radar Chart")

    radar_columns = [
        "Total_Events_Score",
        "Total_Passes_Score",
        "Passing_Accuracy_Score",
        "Shots_On_Target_Score",
        "Total_xG_Score"
    ]

    radar_labels = [
        "Event Involvement",
        "Pass Volume",
        "Passing Accuracy",
        "Shots on Target",
        "Expected Goals"
    ]

    missing_radar = [
        column for column in radar_columns
        if column not in player_rating_data.columns
    ]

    if not missing_radar:

        values1 = [
            float(p1[column]) for column in radar_columns
        ]

        values2 = [
            float(p2[column]) for column in radar_columns
        ]

        angles = np.linspace(
            0,
            2 * np.pi,
            len(radar_labels),
            endpoint=False
        ).tolist()

        angles += angles[:1]
        values1 += values1[:1]
        values2 += values2[:1]

        fig, ax = plt.subplots(
            figsize=(7, 7),
            subplot_kw={"polar": True}
        )

        ax.plot(
            angles,
            values1,
            linewidth=2,
            label=player1_name
        )

        ax.fill(
            angles,
            values1,
            alpha=0.15
        )

        ax.plot(
            angles,
            values2,
            linewidth=2,
            label=player2_name
        )

        ax.fill(
            angles,
            values2,
            alpha=0.15
        )

        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(radar_labels)
        ax.set_ylim(0, 100)

        ax.set_title(
            "Player Performance Comparison",
            pad=25
        )

        ax.legend(
            loc="upper right",
            bbox_to_anchor=(1.35, 1.15)
        )

        st.pyplot(fig)
        plt.close(fig)

    else:
        st.warning(
            f"Radar chart columns missing: {missing_radar}"
        )

    # -------------------------------------
    # COMPARISON SUMMARY
    # -------------------------------------

    rating_difference = (
        float(p1["Overall_Rating"])
        - float(p2["Overall_Rating"])
    )

    if rating_difference > 0:
        st.success(
            f"{player1_name} has the higher match rating "
            f"by {rating_difference:.2f} points."
        )

    elif rating_difference < 0:
        st.success(
            f"{player2_name} has the higher match rating "
            f"by {abs(rating_difference):.2f} points."
        )

    else:
        st.info("Both players have equal match ratings.")

    st.caption(
        "Ratings are relative to the 26 players in this match. "
        "They are experimental analytical scores, not official ratings."
    )

    st.divider()

    # -------------------------------------
    # EXPECTED GOALS ANALYSIS
    # -------------------------------------

    st.subheader("4. Expected Goals (xG) Analysis")

    if not team_xg_data.empty:

        xg_col1, xg_col2, xg_col3 = st.columns(3)

        total_xg = team_xg_data["Total_xG"].sum()
        total_shots = team_xg_data["Total_Shots"].sum()
        total_goals = team_xg_data["Goals"].sum()

        xg_col1.metric("Match xG", f"{total_xg:.3f}")
        xg_col2.metric("Total Shots", int(total_shots))
        xg_col3.metric("Actual Goals", int(total_goals))

        st.write("Team Expected Goals Comparison")

        st.bar_chart(
            team_xg_data,
            x="Team",
            y="Total_xG"
        )

        st.dataframe(
            team_xg_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Team xG dataset not found.")

    st.divider()

    # -------------------------------------
    # PLAYER xG LEADERBOARD
    # -------------------------------------

    st.subheader("5. Player xG Leaderboard")

    if not player_xg_data.empty:

        top_xg_players = player_xg_data.sort_values(
            "Total_xG",
            ascending=False
        )

        st.bar_chart(
            top_xg_players.head(10),
            x="Player",
            y="Total_xG"
        )

        st.dataframe(
            top_xg_players,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Player xG dataset not found.")

    # -------------------------------------
    # SHOT QUALITY
    # -------------------------------------

    st.subheader("6. Shot Quality Distribution")

    if not shot_quality_data.empty:

        st.bar_chart(
            shot_quality_data,
            x="Shot_Quality",
            y="Shot_Count",
            color="Team"
        )

        st.dataframe(
            shot_quality_data,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Shot quality categories use the project's analytical "
            "thresholds: Low below 0.10, Medium from 0.10 to below "
            "0.30, and High at or above 0.30 xG."
        )

    else:
        st.info("Shot quality dataset not found.")

    st.success(
        "Player Intelligence dashboard loaded successfully."
    )