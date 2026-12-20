import pandas as pd
import numpy as np


# Cell 20: Matches played per season
def get_matches_per_season(matches_clean):

    seasons = matches_clean['season'].value_counts().sort_index()

    return seasons


# Cell 56: Total runs by IPL season
def get_season_total_runs(matches_clean, deliveries_clean):

    season_map = matches_clean[['id', 'season']].copy()

    match_runs = deliveries_clean.groupby(
        'match_id'
    )['total_runs'].sum()

    season_map['total_runs'] = season_map['id'].map(match_runs)

    season_total_runs = season_map.groupby(
        'season'
    )['total_runs'].sum()

    return season_total_runs


# Cell 61: Total runs per match by season
def get_match_runs_by_season(matches_clean, deliveries_clean):

    match_runs = deliveries_clean.groupby(
        'match_id'
    )['total_runs'].sum().reset_index()

    match_runs = match_runs.merge(
        matches_clean[['id', 'season']],
        left_on='match_id',
        right_on='id'
    )

    return match_runs[['season', 'total_runs']]


# Cell 61: Winning margin in runs
def get_winning_margins(matches_clean):

    winning_margins = matches_clean[
        matches_clean['result'] == 'runs'
    ]['result_margin'].dropna()

    return winning_margins


# Cell 62: Matches played vs total runs per season
def get_season_comparison(matches_clean, deliveries_clean):

    season_matches = matches_clean.groupby(
        'season'
    ).size().rename('matches')

    season_runs = get_season_total_runs(
        matches_clean,
        deliveries_clean
    ).rename('runs')

    season_df = pd.concat(
        [season_matches, season_runs],
        axis=1
    )

    return season_df


# Cell 62: Runs scored vs deliveries faced per batter
def get_batter_runs_vs_balls(deliveries_clean):

    batter_stats = deliveries_clean.groupby('batter').agg(
        runs=('batsman_runs', 'sum'),
        balls=('batsman_runs', 'size')
    )

    batter_stats = batter_stats[
        batter_stats['balls'] >= 100
    ]

    return batter_stats