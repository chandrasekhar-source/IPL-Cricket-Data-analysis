import pandas as pd
import numpy as np


# Cell 22: Identify all teams
def get_teams(matches_clean):

    teams = pd.unique(
        matches_clean[['team1', 'team2']].values.ravel()
    )

    return teams


# Cell 23: Matches played by each team
def get_team_participation(matches_clean):

    team1_count = matches_clean['team1'].value_counts()
    team2_count = matches_clean['team2'].value_counts()

    total_matches = team1_count.add(
        team2_count,
        fill_value=0
    )

    return total_matches.sort_values(ascending=False)


# Cell 25: Wins by each team
def get_team_wins(matches_clean):

    team_wins = matches_clean['winner'].value_counts()

    return team_wins


# Cell 27: Complete team analysis
def get_team_analysis(matches_clean):

    total_matches = get_team_participation(matches_clean)
    team_wins = get_team_wins(matches_clean)

    team_analysis = pd.DataFrame({
        'Matches_Played': total_matches,
        'Wins': team_wins
    })

    team_analysis['Wins'] = team_analysis['Wins'].fillna(0)

    team_analysis['Win_Percentage'] = (
        team_analysis['Wins'] /
        team_analysis['Matches_Played']
    ) * 100

    team_analysis = team_analysis.sort_values(
        'Win_Percentage',
        ascending=False
    )

    return team_analysis


# Cell 28: Statistical analysis
def get_win_percentage_statistics(team_analysis):

    win_percentages = (
        team_analysis['Win_Percentage']
        .dropna()
        .to_numpy()
    )

    statistics = {
        'Average': np.mean(win_percentages),
        'Highest': np.max(win_percentages),
        'Lowest': np.min(win_percentages),
        'Standard Deviation': np.std(win_percentages)
    }

    return statistics