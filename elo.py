import matplotlib.pyplot as plt
import pandas as pd
from data import league_table

START_RATING = 1500.0
K = 20.0
HOME_ADVANTAGE = 60.0

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.rcParams['font.size'] = 11

def expected_score(home_rating: float, away_rating: float) -> float:
    """ Return the home team's expected score, between 0 and 1. """
    return (1 / (1 + 10 ** ((away_rating - (home_rating + HOME_ADVANTAGE)) / 400)))

def run_elo(matches: pd.DataFrame) -> pd.DataFrame:
    """ Return matches with new columns HomeElo and AwayElo. """
    ratings: dict[str, float] = {}                  # Current rating of every seen club
    rated = matches.copy()                          
    rated[["HomeElo", "AwayElo"]] = START_RATING    
    home_score = {'H': 1.0, 'D': 0.5, 'A': 0.0}     # Actual score of home team
    curr_season = rated.loc[0, "Season"]            # Season checker

    for i in rated.itertuples():
        # At the beginning of each new season, promoted clubs start with average elo of the previous season's relegated clubs
        if (i.Season != curr_season):
            prev_season = curr_season
            prev_teams = league_table(rated[rated["Season"] == prev_season]).loc[:,"Team"].values
            relegated_teams = league_table(rated[rated["Season"] == prev_season]).loc[18:,"Team"]
            promotion_START_RATING = (ratings[relegated_teams.iloc[0]] + ratings[relegated_teams.iloc[1]] + ratings[relegated_teams.iloc[2]]) / 3
            for j in rated[rated["Season"] == i.Season].itertuples():
                if (j.HomeTeam not in prev_teams): ratings[j.HomeTeam] = promotion_START_RATING
                if (j.AwayTeam not in prev_teams): ratings[j.AwayTeam] = promotion_START_RATING
        
        # Update season after necessary calculation of promotion start rating
        curr_season = i.Season

        # For the first season, ever club starts at START_RATING = 1500.0
        if (i.HomeTeam not in ratings): ratings[i.HomeTeam] = START_RATING
        if (i.AwayTeam not in ratings): ratings[i.AwayTeam] = START_RATING

        # Record pre-match ratings
        rated.loc[i.Index, "HomeElo"] = ratings[i.HomeTeam]
        rated.loc[i.Index, "AwayElo"] = ratings[i.AwayTeam]

        # Update ratings after a match using the elo formula
        elo_change = K * (home_score[i.FTR] - expected_score(ratings[i.HomeTeam], ratings[i.AwayTeam]))
        ratings[i.HomeTeam] += elo_change
        ratings[i.AwayTeam] -= elo_change

    return rated

def plot_ratings(rated: pd.DataFrame, teams: list[str]) -> None:
    """ Plot rating against date for the chosen teams. """
    # Create dataframe of teams and their elos with respect to date
    home_elos = rated[["Date","HomeTeam","HomeElo"]].rename(columns={"HomeTeam":"Team"})
    away_elos = rated[["Date","AwayTeam","AwayElo"]].rename(columns={"AwayTeam":"Team"})
    team_elos = pd.concat([home_elos, away_elos], ignore_index=True).sort_values(by=["Team","Date"])
    team_elos = team_elos.fillna(0)
    team_elos["Elo"] = team_elos["HomeElo"] + team_elos["AwayElo"]
    team_elos = team_elos.drop(columns=["HomeElo","AwayElo"])
    team_elos.index = team_elos["Team"]

    # Plot elos of chosen teams with respect to date
    for i in teams:
        plt.plot(team_elos["Date"][team_elos["Team"] == i], team_elos.loc[i]["Elo"], label=i)
    plt.xlabel("Date")
    plt.ylabel("Elo")
    plt.legend()
    plt.grid(True)
    plt.show()