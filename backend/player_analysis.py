import pandas as pd
import numpy as np


# Cell 31: Top 10 run scorers
def get_top_run_scorers(deliveries_clean, top_n=10):

    player_runs = deliveries_clean.groupby(
        'batter'
    )['batsman_runs'].sum().sort_values(ascending=False)

    return player_runs.head(top_n)


# Cells 34-35: Dismissal types
def get_dismissal_analysis(deliveries_clean):

    dismissal_counts = deliveries_clean[
        'dismissal_kind'
    ].value_counts()

    return dismissal_counts


# Cells 36-37: Top wicket takers
def get_top_wicket_takers(deliveries_clean, top_n=10):

    wickets = deliveries_clean[
        deliveries_clean['player_dismissed'].notna()
    ]['bowler'].value_counts()

    return wickets.head(top_n)


# Cells 38-39: Player of the Match awards
def get_player_of_match_awards(matches_clean, top_n=10):

    player_of_match = matches_clean[
        'player_of_match'
    ].value_counts()

    return player_of_match.head(top_n)


# Cell 40: Player of the Match statistics
def get_pom_statistics(matches_clean):

    player_of_match = matches_clean[
        'player_of_match'
    ].value_counts()

    pom_values = player_of_match.to_numpy()

    statistics = {
        'Average': np.mean(pom_values),
        'Maximum': np.max(pom_values),
        'Median': np.median(pom_values),
        'Standard Deviation': np.std(pom_values)
    }

    return statistics