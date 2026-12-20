import pandas as pd
import numpy as np


# Cell 50: Match result counts
def get_match_results(matches_clean):

    result_counts = matches_clean['result'].value_counts()

    return result_counts


# Cells 51-53: First innings team
def get_first_innings_team(deliveries_clean):

    first_innings_team = (
        deliveries_clean[deliveries_clean['inning'] == 1]
        .groupby('match_id')['batting_team']
        .first()
    )

    return first_innings_team


# Cells 54-55: Batting first vs chasing
def get_win_type_analysis(matches_clean, deliveries_clean):

    first_innings_team = get_first_innings_team(deliveries_clean)

    match_analysis = matches_clean[['id', 'winner']].copy()

    match_analysis['first_innings_team'] = (
        match_analysis['id'].map(first_innings_team)
    )

    # Exclude matches with missing winner or first innings team
    match_analysis = match_analysis.dropna(
        subset=['winner', 'first_innings_team']
    )

    match_analysis['win_type'] = np.where(
        match_analysis['winner'] == match_analysis['first_innings_team'],
        'Batting First',
        'Chasing'
    )

    return match_analysis


# Cell 60: Total runs per match
def get_match_total_runs(deliveries_clean):

    match_runs = deliveries_clean.groupby(
        'match_id'
    )['total_runs'].sum()

    return match_runs


# Additional match statistics
def get_match_statistics(matches_clean, deliveries_clean):

    statistics = {
        'Total Matches': len(matches_clean),
        'Total Teams': len(
            pd.unique(matches_clean[['team1', 'team2']].values.ravel())
        ),
        'Total Players': deliveries_clean['batter'].nunique(),
        'Total Runs': deliveries_clean['total_runs'].sum(),
        'Total Seasons': matches_clean['season'].nunique()
    }

    return statistics