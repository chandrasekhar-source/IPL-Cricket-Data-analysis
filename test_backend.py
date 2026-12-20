from backend.data_loader import load_ipl_data

from backend.team_analysis import (
    get_teams,
    get_team_participation,
    get_team_wins,
    get_team_analysis,
    get_win_percentage_statistics
)

from backend.player_analysis import (
    get_top_run_scorers,
    get_dismissal_analysis,
    get_top_wicket_takers,
    get_player_of_match_awards,
    get_pom_statistics
)

from backend.match_analysis import (
    get_match_results,
    get_first_innings_team,
    get_win_type_analysis,
    get_match_total_runs,
    get_match_statistics
)

from backend.toss_analysis import (
    get_toss_decisions,
    get_toss_match_comparison,
    get_toss_results
)

from backend.venue_analysis import (
    get_top_venues,
    get_top_cities
)

from backend.season_analysis import (
    get_matches_per_season,
    get_season_total_runs,
    get_match_runs_by_season,
    get_winning_margins,
    get_season_comparison,
    get_batter_runs_vs_balls
)


# Load datasets
matches, deliveries = load_ipl_data()

print("\nDATA LOADED SUCCESSFULLY")
print("Matches:", matches.shape)
print("Deliveries:", deliveries.shape)


# Team analysis
print("\nTEAM ANALYSIS")
print(get_team_analysis(matches).head())
print(get_win_percentage_statistics(get_team_analysis(matches)))


# Player analysis
print("\nPLAYER ANALYSIS")
print(get_top_run_scorers(deliveries))
print(get_top_wicket_takers(deliveries))
print(get_player_of_match_awards(matches))


# Match analysis
print("\nMATCH ANALYSIS")
print(get_match_results(matches))
print(get_win_type_analysis(matches, deliveries))
print(get_match_statistics(matches, deliveries))


# Toss analysis
print("\nTOSS ANALYSIS")
print(get_toss_decisions(matches))
print(get_toss_match_comparison(matches))


# Venue analysis
print("\nVENUE ANALYSIS")
print(get_top_venues(matches))
print(get_top_cities(matches))


# Season analysis
print("\nSEASON ANALYSIS")
print(get_matches_per_season(matches))
print(get_season_total_runs(matches, deliveries))
print(get_season_comparison(matches, deliveries))
print(get_batter_runs_vs_balls(deliveries))

print("\nALL BACKEND TESTS COMPLETED!")