import pandas as pd


# Cell 41: Toss decision counts
def get_toss_decisions(matches_clean):

    return matches_clean['toss_decision'].value_counts()


# Cell 43: Toss winner also won the match
def get_toss_match_comparison(matches_clean):

    valid_matches = matches_clean.dropna(
        subset=['toss_winner', 'winner']
    )

    toss_match_same = (
        valid_matches['toss_winner'] == valid_matches['winner']
    )

    return {
        'Toss Winner Won Match': int(toss_match_same.sum()),
        'Toss Winner Lost Match': int((~toss_match_same).sum()),
        'Total Matches': len(valid_matches),
        'Percentage': toss_match_same.mean() * 100
    }


# Cell 44: Toss result counts
def get_toss_results(matches_clean):

    valid_matches = matches_clean.dropna(
        subset=['toss_winner', 'winner']
    )

    toss_match_same = (
        valid_matches['toss_winner'] == valid_matches['winner']
    )

    return pd.Series({
        'Toss Winner Won Match': toss_match_same.sum(),
        'Toss Winner Lost Match': (~toss_match_same).sum()
    })