import pandas as pd


# Cell 46: Matches played at each venue
def get_venue_matches(matches_clean):

    venue_matches = matches_clean['venue'].value_counts()

    return venue_matches


# Cell 46: Top 10 venues
def get_top_venues(matches_clean, top_n=10):

    venue_matches = get_venue_matches(matches_clean)

    return venue_matches.head(top_n)


# Cell 48: Matches played in each city
def get_city_matches(matches_clean):

    city_matches = matches_clean['city'].value_counts()

    return city_matches


# Cell 48: Top 10 cities
def get_top_cities(matches_clean, top_n=10):

    city_matches = get_city_matches(matches_clean)

    return city_matches.head(top_n)