import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from backend.data_loader import load_ipl_data
from backend.team_analysis import get_team_analysis, get_win_percentage_statistics
from backend.player_analysis import (
    get_top_run_scorers,
    get_dismissal_analysis,
    get_top_wicket_takers,
    get_player_of_match_awards,
    get_pom_statistics
)

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="IPL Analytics Dashboard",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DARK THEME
# ============================================================

st.markdown(
    """
    <style>

    /* ---------- MAIN APP ---------- */

    .stApp {
        background-color: #070d1c;
        color: #ffffff;
    }

    .main {
        background-color: #070d1c;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }


    /* ---------- HEADER ---------- */

    header[data-testid="stHeader"] {
        background-color: #070d1c;
    }

    [data-testid="stToolbar"] {
        background-color: #070d1c;
    }


    /* ---------- SIDEBAR ---------- */

    section[data-testid="stSidebar"] {
        background-color: #050a16;
        border-right: 1px solid #17243a;
    }

    section[data-testid="stSidebar"] * {
        color: #e5e7eb;
    }


    /* ---------- SIDEBAR SELECTBOX ---------- */

    section[data-testid="stSidebar"] div[data-baseweb="select"] {
        background-color: #0c172b;
        border: 1px solid #294d78;
        border-radius: 8px;
    }

    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #0c172b;
        color: #ffffff;
    }


    /* ---------- TITLES ---------- */

    .dashboard-subtitle {
        color: #8ea4c2;
        font-size: 14px;
        margin-top: -12px;
        margin-bottom: 25px;
    }


    /* ---------- METRIC CARDS ---------- */

    div[data-testid="stMetric"] {
        background-color: #0c172b;
        border: 1px solid #294d78;
        border-radius: 15px;
        padding: 18px;
        min-height: 105px;
    }

    div[data-testid="stMetricLabel"] {
        color: #8ea4c2;
        font-size: 12px;
        font-weight: 700;
    }

    div[data-testid="stMetricValue"] {
        color: #ffffff;
        font-size: 28px;
        font-weight: 800;
    }


    /* ---------- DATAFRAME ---------- */

    [data-testid="stDataFrame"] {
        border: 1px solid #294d78;
        border-radius: 12px;
        overflow: hidden;
    }


    /* ---------- FOOTER ---------- */

    .footer-line {
        margin-top: 40px;
        padding-top: 20px;
        border-top: 1px solid #17243a;
        text-align: center;
        color: #64748b;
        font-size: 12px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    matches, deliveries = load_ipl_data()

    return matches, deliveries


# ============================================================
# LOAD DATA SAFELY
# ============================================================

try:

    matches, deliveries = load_data()

except FileNotFoundError:

    st.error(
        "❌ CSV files not found.\n\n"
        "Keep these files in the same folder as app.py:\n\n"
        "• matches.csv\n"
        "• deliveries.csv"
    )

    st.stop()

except Exception as e:

    st.error(
    "CSV files not found. Please keep both files "
    "inside the ipl_data folder:\n\n"
    "• ipl_data/matches.csv\n"
    "• ipl_data/deliveries.csv"
)

    st.stop()


# ============================================================
# CHECK COLUMNS
# ============================================================

required_matches = [
    "id",
    "season",
    "team1",
    "team2",
    "winner",
    "toss_winner",
    "toss_decision",
    "venue",
    "city",
    "player_of_match"
]

required_deliveries = [
    "match_id",
    "batter",
    "bowler",
    "batsman_runs",
    "total_runs",
    "player_dismissed"
]

missing_matches = [
    column
    for column in required_matches
    if column not in matches.columns
]

missing_deliveries = [
    column
    for column in required_deliveries
    if column not in deliveries.columns
]

if missing_matches:

    st.error(
        "❌ Missing columns in matches.csv:\n\n"
        + ", ".join(missing_matches)
    )

    st.stop()


if missing_deliveries:

    st.error(
        "❌ Missing columns in deliveries.csv:\n\n"
        + ", ".join(missing_deliveries)
    )

    st.stop()


# ============================================================
# SEASON NORMALIZATION
# ============================================================

# The dataset uses:
# 2007/08 -> IPL 2008
# 2009/10 -> IPL 2010
# 2020/21 -> IPL 2020

season_display_map = {
    "2007/08": "2008",
    "2009": "2009",
    "2009/10": "2010",
    "2011": "2011",
    "2012": "2012",
    "2013": "2013",
    "2014": "2014",
    "2015": "2015",
    "2016": "2016",
    "2017": "2017",
    "2018": "2018",
    "2019": "2019",
    "2020/21": "2020",
    "2021": "2021",
    "2022": "2022",
    "2023": "2023",
    "2024": "2024"
}


matches["season_raw"] = matches["season"].astype(str)

matches["season_display"] = (
    matches["season_raw"]
    .map(season_display_map)
    .fillna(matches["season_raw"])
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_number(value):

    return f"{int(value):,}"


def get_all_teams(data):

    teams = pd.unique(
        data[
            ["team1", "team2"]
        ].values.ravel()
    )

    teams = [
        str(team)
        for team in teams
        if pd.notna(team)
    ]

    return sorted(teams)


def apply_filters(
    match_data,
    delivery_data,
    selected_season,
    selected_team
):

    filtered_matches = match_data.copy()

    # -------------------------
    # SEASON
    # -------------------------

    if selected_season != "All Seasons":

        filtered_matches = filtered_matches[
            filtered_matches["season_display"]
            == selected_season
        ]


    # -------------------------
    # TEAM
    # -------------------------

    if selected_team != "All Teams":

        filtered_matches = filtered_matches[
            (
                filtered_matches["team1"]
                == selected_team
            )
            |
            (
                filtered_matches["team2"]
                == selected_team
            )
        ]


    # -------------------------
    # DELIVERY DATA
    # -------------------------

    match_ids = filtered_matches["id"].tolist()

    filtered_deliveries = delivery_data[
        delivery_data["match_id"].isin(match_ids)
    ].copy()

    return (
        filtered_matches,
        filtered_deliveries
    )


def style_plot(fig, height=420):

    fig.update_layout(

        height=height,

        paper_bgcolor="#0b1528",

        plot_bgcolor="#0b1528",

        font=dict(
            color="#dbeafe",
            family="Arial"
        ),

        margin=dict(
            l=60,
            r=35,
            t=40,
            b=60
        ),

        xaxis=dict(
            gridcolor="#263850",
            zerolinecolor="#263850",
            tickfont=dict(
                color="#9db0c8"
            ),
            title_font=dict(
                color="#9db0c8"
            )
        ),

        yaxis=dict(
            gridcolor="#263850",
            zerolinecolor="#263850",
            tickfont=dict(
                color="#9db0c8"
            ),
            title_font=dict(
                color="#9db0c8"
            )
        ),

        legend=dict(
            font=dict(
                color="#dbeafe"
            ),
            bgcolor="rgba(0,0,0,0)"
        )
    )

    return fig


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 🏏 IPL ANALYTICS")

    st.caption(
        "CRICKET DATA INTELLIGENCE"
    )

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Navigation",
       [
        "🏠 Overview",
        "🏆 Teams",
        "👤 Players",
        "🪙 Toss Analysis",
        "📍 Venues",
        "📈 Season Trends",
        "📊 Match Insights",
        "📋 Data Explorer"
       ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### FILTERS")

    # Season filter
    season_list = sorted(
        matches["season_display"]
        .dropna()
        .unique()
        .tolist(),
        key=lambda x: int(x)
    )

    selected_season = st.selectbox(
        "Season",
        ["All Seasons"] + season_list
    )


    # Team filter
    selected_team = st.selectbox(
        "Team",
        ["All Teams"] + get_all_teams(matches)
    )


    st.divider()

    st.caption(
        "IPL Cricket Data Analysis System"
    )


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_matches, filtered_deliveries = apply_filters(
    matches,
    deliveries,
    selected_season,
    selected_team
)


# ============================================================
# GLOBAL KPIs
# ============================================================

total_matches = len(filtered_matches)


if selected_team == "All Teams":

    total_teams = len(
        get_all_teams(filtered_matches)
    )

else:

    total_teams = 1


total_players = (
    filtered_deliveries["batter"]
    .nunique()
)


total_seasons = (
    filtered_matches["season_display"]
    .nunique()
)


total_runs = (
    filtered_deliveries["total_runs"]
    .sum()
)


# ============================================================
# OVERVIEW
# ============================================================

if page == "🏠 Overview":

    st.title("🏏 IPL Analytics Dashboard")

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Interactive analysis of IPL cricket data'
        '</div>',
        unsafe_allow_html=True
    )


    # ========================================================
    # KPI CARDS
    # ========================================================

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:

        st.metric(
            "🏏 MATCHES",
            format_number(total_matches)
        )

    with c2:

        st.metric(
            "🏆 TEAMS",
            format_number(total_teams)
        )

    with c3:

        st.metric(
            "👤 PLAYERS",
            format_number(total_players)
        )

    with c4:

        st.metric(
            "📅 SEASONS",
            format_number(total_seasons)
        )

    with c5:

        st.metric(
            "🏃 TOTAL RUNS",
            format_number(total_runs)
        )


    # ========================================================
    # MATCHES BY SEASON
    # ========================================================

    st.subheader("📊 Matches by Season")

    season_matches = (
        filtered_matches
        .groupby(
            "season_display",
            sort=False
        )
        .size()
        .reset_index(
            name="Matches"
        )
    )


    # Explicitly sort seasons numerically
    season_matches["season_num"] = (
        season_matches["season_display"]
        .astype(int)
    )

    season_matches = (
        season_matches
        .sort_values("season_num")
    )


    fig = px.bar(
        season_matches,
        x="season_display",
        y="Matches",
        text="Matches"
    )


    fig.update_traces(
        marker_color="#6366f1",
        textposition="outside",
        textfont=dict(
            color="#ffffff"
        )
    )


    # IMPORTANT:
    # Force every season label to appear.
    fig.update_xaxes(
        type="category",
        categoryorder="array",
        categoryarray=season_matches[
            "season_display"
        ].tolist(),
        tickmode="array",
        tickvals=season_matches[
            "season_display"
        ].tolist(),
        ticktext=season_matches[
            "season_display"
        ].tolist()
    )


    fig.update_layout(
        xaxis_title="Season",
        yaxis_title="Matches"
    )


    fig = style_plot(
        fig,
        450
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # ========================================================
    # TEAM WINS + TOP RUNS
    # ========================================================

    left, right = st.columns(2)


    # --------------------------------------------------------
    # TEAM WINS
    # --------------------------------------------------------

    with left:

        st.subheader("🏆 Team Wins")

        team_wins = (
            filtered_matches["winner"]
            .dropna()
            .value_counts()
            .head(10)
            .reset_index()
        )

        team_wins.columns = [
            "Team",
            "Wins"
        ]


        fig = px.bar(
            team_wins,
            x="Wins",
            y="Team",
            orientation="h",
            text="Wins"
        )


        fig.update_traces(
            marker_color="#22c55e",
            textposition="outside"
        )


        fig = style_plot(
            fig,
            430
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # --------------------------------------------------------
    # TOP RUN SCORERS
    # --------------------------------------------------------

    with right:

        st.subheader("🏏 Top Run Scorers")

        top_runs = (
            filtered_deliveries
            .groupby("batter")[
                "batsman_runs"
            ]
            .sum()
            .sort_values(
                ascending=False
            )
            .head(10)
            .reset_index()
        )

        top_runs.columns = [
            "Player",
            "Runs"
        ]


        fig = px.bar(
            top_runs,
            x="Runs",
            y="Player",
            orientation="h",
            text="Runs"
        )


        fig.update_traces(
            marker_color="#f59e0b",
            textposition="outside"
        )


        fig = style_plot(
            fig,
            430
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# TEAMS
# ============================================================

elif page == "🏆 Teams":

    st.title("🏆 Team Performance")

    st.caption(
        "Team participation, wins and win percentage"
    )


        # ========================================================
    # TEAM ANALYSIS - BACKEND
    # ========================================================

    team_analysis = get_team_analysis(filtered_matches)

    # Convert backend results into dashboard format
    team_stats = team_analysis.reset_index()

    team_stats.columns = [
        "Team",
        "Matches Played",
        "Wins",
        "Win Percentage"
    ]

    team_stats["Matches Played"] = (
        team_stats["Matches Played"].astype(int)
    )

    team_stats["Wins"] = (
        team_stats["Wins"].astype(int)
    )

    team_stats = team_stats.sort_values(
        "Win Percentage",
        ascending=False
    )

    # Win percentage statistics
    win_statistics = get_win_percentage_statistics(
        team_analysis
    )
    # ========================================================
    # CHART
    # ========================================================

    st.subheader("📊 Team Win Percentage")

    chart_team = team_stats.head(10).copy()


    fig = px.bar(
        chart_team,
        x="Win Percentage",
        y="Team",
        orientation="h",
        text="Win Percentage"
    )


    fig.update_traces(
        marker_color="#6366f1",
        texttemplate="%{text:.1f}%",
        textposition="outside"
    )


    fig.update_layout(
        xaxis_title="Win Percentage",
        yaxis_title="Team"
    )


    fig = style_plot(
        fig,
        450
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # ========================================================
    # TABLE
    # ========================================================

    st.subheader("📋 Team Statistics")


    display_team_stats = team_stats.copy()

    display_team_stats[
        "Win Percentage"
    ] = display_team_stats[
        "Win Percentage"
    ].map(
        lambda x: f"{x:.2f}%"
    )


    st.dataframe(
        display_team_stats,
        use_container_width=True,
        hide_index=True,
        height=500
    )


# ============================================================
# PLAYERS
# ============================================================

elif page == "👤 Players":

    st.title("👤 Player Analysis")

    st.caption(
        "Top run scorers, wicket takers and Player of the Match awards"
    )

    left, right = st.columns(2)

    # ========================================================
    # RUNS
    # ========================================================

    with left:

        st.subheader("🏏 Top Run Scorers")

        # Backend calculation
        player_runs = (
            get_top_run_scorers(
                filtered_deliveries,
                top_n=10
            )
            .reset_index()
        )

        player_runs.columns = [
            "Player",
            "Runs"
        ]

        fig = px.bar(
            player_runs,
            x="Runs",
            y="Player",
            orientation="h",
            text="Runs"
        )

        fig.update_traces(
            marker_color="#f59e0b",
            textposition="outside"
        )

        fig = style_plot(
            fig,
            450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ========================================================
    # WICKETS
    # ========================================================

    with right:

        st.subheader("🎯 Top Wicket Takers")

        # Backend calculation
        wickets = (
            get_top_wicket_takers(
                filtered_deliveries,
                top_n=10
            )
            .reset_index()
        )

        wickets.columns = [
            "Player",
            "Wickets"
        ]

        fig = px.bar(
            wickets,
            x="Wickets",
            y="Player",
            orientation="h",
            text="Wickets"
        )

        fig.update_traces(
            marker_color="#ef4444",
            textposition="outside"
        )

        fig = style_plot(
            fig,
            450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ========================================================
    # PLAYER OF MATCH
    # ========================================================

    st.subheader(
        "🏅 Player of the Match Awards"
    )

    # Backend calculation
    pom = (
        get_player_of_match_awards(
            filtered_matches,
            top_n=10
        )
        .reset_index()
    )

    pom.columns = [
        "Player",
        "Awards"
    ]

    fig = px.bar(
        pom,
        x="Player",
        y="Awards",
        text="Awards"
    )

    fig.update_traces(
        marker_color="#a855f7",
        textposition="outside"
    )

    fig = style_plot(
        fig,
        430
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )



# ============================================================
# TOSS ANALYSIS
# ============================================================

elif page == "🪙 Toss Analysis":

    st.title("🪙 Toss Analysis")

    st.caption(
        "Toss decisions and match outcomes"
    )


    left, right = st.columns(2)


    # ========================================================
    # TOSS DECISION
    # ========================================================

    with left:

        st.subheader("🪙 Toss Decisions")


        toss_decisions = (
            filtered_matches[
                "toss_decision"
            ]
            .dropna()
            .value_counts()
            .reset_index()
        )


        toss_decisions.columns = [
            "Decision",
            "Count"
        ]


        fig = px.pie(
            toss_decisions,
            names="Decision",
            values="Count",
            hole=0.55
        )


        fig.update_traces(
            textfont_color="#ffffff"
        )


        fig = style_plot(
            fig,
            420
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # ========================================================
    # TOSS WINNER
    # ========================================================

    with right:

        st.subheader(
            "🏆 Toss Winner vs Match Winner"
        )


        toss_won_match = (
            filtered_matches[
                "toss_winner"
            ]
            ==
            filtered_matches[
                "winner"
            ]
        )


        toss_result = pd.DataFrame(
            {
                "Result": [
                    "Toss Winner Won",
                    "Toss Winner Lost"
                ],

                "Matches": [
                    int(
                        toss_won_match.sum()
                    ),

                    int(
                        (~toss_won_match).sum()
                    )
                ]
            }
        )


        fig = px.pie(
            toss_result,
            names="Result",
            values="Matches",
            hole=0.55
        )


        fig.update_traces(
            textfont_color="#ffffff"
        )


        fig = style_plot(
            fig,
            420
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # ========================================================
    # TOSS PERCENTAGE
    # ========================================================

    if len(toss_won_match) > 0:

        percentage = (
            toss_won_match.mean()
            * 100
        )

    else:

        percentage = 0


    st.info(
        f"Toss winner also won "
        f"{percentage:.2f}% of the filtered matches."
    )


# ============================================================
# VENUES
# ============================================================

elif page == "📍 Venues":

    st.title("📍 Venue Analysis")

    st.caption(
        "IPL matches by venue and city"
    )


    left, right = st.columns(2)


    # ========================================================
    # VENUES
    # ========================================================

    with left:

        st.subheader("🏟️ Top Venues")


        venue_data = (
            filtered_matches[
                "venue"
            ]
            .dropna()
            .value_counts()
            .head(10)
            .reset_index()
        )


        venue_data.columns = [
            "Venue",
            "Matches"
        ]


        fig = px.bar(
            venue_data,
            x="Matches",
            y="Venue",
            orientation="h",
            text="Matches"
        )


        fig.update_traces(
            marker_color="#06b6d4",
            textposition="outside"
        )


        fig = style_plot(
            fig,
            470
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # ========================================================
    # CITIES
    # ========================================================

    with right:

        st.subheader("🌆 Top Cities")


        city_data = (
            filtered_matches[
                "city"
            ]
            .dropna()
            .value_counts()
            .head(10)
            .reset_index()
        )


        city_data.columns = [
            "City",
            "Matches"
        ]


        fig = px.bar(
            city_data,
            x="Matches",
            y="City",
            orientation="h",
            text="Matches"
        )


        fig.update_traces(
            marker_color="#14b8a6",
            textposition="outside"
        )


        fig = style_plot(
            fig,
            470
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# SEASON TRENDS
# ============================================================

elif page == "📈 Season Trends":

    st.title("📈 Season Trends")

    st.caption(
        "Season-wise IPL match and run trends"
    )


    # ========================================================
    # RUNS BY MATCH
    # ========================================================

    match_runs = (
        filtered_deliveries
        .groupby("match_id")[
            "total_runs"
        ]
        .sum()
        .reset_index()
    )


    season_mapping = (
        filtered_matches[
            [
                "id",
                "season_display"
            ]
        ]
        .drop_duplicates()
    )


    match_runs = match_runs.merge(
        season_mapping,
        left_on="match_id",
        right_on="id",
        how="inner"
    )


    season_runs = (
        match_runs
        .groupby(
            "season_display"
        )[
            "total_runs"
        ]
        .sum()
        .reset_index()
    )


    season_runs["season_num"] = (
        season_runs["season_display"]
        .astype(int)
    )


    season_runs = (
        season_runs
        .sort_values("season_num")
    )


    # ========================================================
    # RUN TREND
    # ========================================================

    st.subheader(
        "🏃 Total Runs by Season"
    )


    fig = px.line(
        season_runs,
        x="season_display",
        y="total_runs",
        markers=True
    )


    fig.update_traces(
        line=dict(
            color="#8b5cf6",
            width=3
        ),

        marker=dict(
            size=8
        )
    )


    fig.update_xaxes(
        type="category",
        categoryorder="array",
        categoryarray=season_runs[
            "season_display"
        ].tolist(),
        tickmode="array",
        tickvals=season_runs[
            "season_display"
        ].tolist(),
        ticktext=season_runs[
            "season_display"
        ].tolist()
    )


    fig.update_layout(
        xaxis_title="Season",
        yaxis_title="Total Runs"
    )


    fig = style_plot(
        fig,
        440
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )


    # ========================================================
    # MATCH TREND
    # ========================================================

    season_match_count = (
        filtered_matches
        .groupby(
            "season_display"
        )
        .size()
        .reset_index(
            name="Matches"
        )
    )


    season_match_count["season_num"] = (
        season_match_count[
            "season_display"
        ]
        .astype(int)
    )


    season_match_count = (
        season_match_count
        .sort_values("season_num")
    )


    st.subheader(
        "📊 Matches by Season"
    )


    fig = px.bar(
        season_match_count,
        x="season_display",
        y="Matches",
        text="Matches"
    )


    fig.update_traces(
        marker_color="#3b82f6",
        textposition="outside"
    )


    fig.update_xaxes(
        type="category",
        categoryorder="array",
        categoryarray=season_match_count[
            "season_display"
        ].tolist(),
        tickmode="array",
        tickvals=season_match_count[
            "season_display"
        ].tolist(),
        ticktext=season_match_count[
            "season_display"
        ].tolist()
    )


    fig = style_plot(
        fig,
        430
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ============================================================
# MATCH INSIGHTS
# ============================================================

elif page == "📊 Match Insights":

    st.title("📊 Advanced Match Insights")

    st.caption(
        "Discover match-level patterns and understand IPL match outcomes"
    )

    # Get all deliveries belonging to the filtered matches.
    # This preserves both teams' deliveries even when a team filter is active.

    match_ids = filtered_matches["id"].unique()

    insight_deliveries = deliveries[
        deliveries["match_id"].isin(match_ids)
    ].copy()

    # ========================================================
    # 1. BATTING FIRST VS CHASING
    # ========================================================

    st.subheader("🏏 Batting First vs Chasing")

    first_innings_team = (
        insight_deliveries[
            insight_deliveries["inning"] == 1
        ]
        .groupby("match_id")["batting_team"]
        .first()
    )

    match_insights = filtered_matches[
        ["id", "winner"]
    ].copy()

    match_insights["first_innings_team"] = (
        match_insights["id"].map(first_innings_team)
    )

    match_insights = match_insights.dropna(
        subset=["winner", "first_innings_team"]
    )

    match_insights["Win Type"] = np.where(
        match_insights["winner"] ==
        match_insights["first_innings_team"],
        "Batting First",
        "Chasing"
    )

    win_type_counts = (
        match_insights["Win Type"]
        .value_counts()
        .reset_index()
    )

    win_type_counts.columns = ["Win Type", "Wins"]

    if not win_type_counts.empty:

        fig = px.pie(
            win_type_counts,
            names="Win Type",
            values="Wins",
            hole=0.55,
            title="Match Wins by Batting Order"
        )

        fig.update_traces(
            textinfo="label+percent+value"
        )

        fig = style_plot(fig, 420)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("Not enough data for this analysis.")

    # ========================================================
    # 2. TOTAL RUNS DISTRIBUTION
    # ========================================================

    st.divider()

    st.subheader("📈 Total Runs Distribution")

    match_runs = (
        insight_deliveries
        .groupby("match_id")["total_runs"]
        .sum()
        .reset_index()
    )

    match_runs.columns = ["id", "Total Runs"]

    if not match_runs.empty:

        fig = px.histogram(
            match_runs,
            x="Total Runs",
            nbins=30,
            title="Distribution of Total Runs per Match"
        )

        fig.update_layout(
            xaxis_title="Total Runs in a Match",
            yaxis_title="Number of Matches"
        )

        fig = style_plot(fig, 420)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No match-run data available.")

    # ========================================================
    # 3. WINNING MARGIN ANALYSIS
    # ========================================================

    st.divider()

    st.subheader("🏆 Winning Margin Analysis")

    if (
        "result" in filtered_matches.columns
        and "result_margin" in filtered_matches.columns
    ):

        run_wins = filtered_matches[
            (filtered_matches["result"] == "runs")
            & (filtered_matches["result_margin"].notna())
        ].copy()

        if not run_wins.empty:

            fig = px.histogram(
                run_wins,
                x="result_margin",
                nbins=25,
                title="Distribution of Winning Margins (Runs)"
            )

            fig.update_layout(
                xaxis_title="Winning Margin (Runs)",
                yaxis_title="Number of Matches"
            )

            fig = style_plot(fig, 420)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No matches won by runs in the selected filters.")

    else:
        st.info(
            "Winning margin columns are not available in this dataset."
        )

    # ========================================================
    # 4. SEASON-WISE RUN DISTRIBUTION
    # ========================================================

    st.divider()

    st.subheader("📅 Season-wise Scoring Patterns")

    season_run_data = match_runs.merge(
        filtered_matches[["id", "season_display"]],
        on="id",
        how="inner"
    )

    if not season_run_data.empty:

        fig = px.box(
            season_run_data,
            x="season_display",
            y="Total Runs",
            points="outliers",
            title="Match Score Distribution Across Seasons"
        )

        fig.update_layout(
            xaxis_title="Season",
            yaxis_title="Total Runs per Match"
        )

        fig = style_plot(fig, 450)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No season-wise scoring data available.")
# ============================================================
# DATA EXPLORER
# ============================================================

elif page == "📋 Data Explorer":

    st.title("📋 Data Explorer")

    st.caption(
        "Explore the IPL match and delivery datasets"
    )


    dataset_choice = st.radio(
        "Select Dataset",
        [
            "Match Data",
            "Delivery Data"
        ],
        horizontal=True
    )


    # ========================================================
    # MATCH DATA
    # ========================================================

    if dataset_choice == "Match Data":

        st.subheader(
            "🏏 Match Dataset"
        )

        st.write(
            f"Showing "
            f"**{len(filtered_matches):,}** "
            f"match records."
        )


        st.dataframe(
            filtered_matches,
            use_container_width=True,
            height=550,
            hide_index=True
        )


    # ========================================================
    # DELIVERY DATA
    # ========================================================

    else:

        st.subheader(
            "🏃 Delivery Dataset"
        )

        st.write(
            f"Showing "
            f"**{len(filtered_deliveries):,}** "
            f"delivery records."
        )


        st.dataframe(
            filtered_deliveries,
            use_container_width=True,
            height=550,
            hide_index=True
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer-line">
        🏏 IPL Cricket Data Analysis System
        <br><br>
        Built using Python • Pandas • NumPy • Plotly • Streamlit
    </div>
    """,
    unsafe_allow_html=True
)