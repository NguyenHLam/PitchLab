import pandas as pd
from data import load_season, league_table
from elo import run_elo, plot_ratings

def main():
    # Load ten seasons from 2016/2017 to 2025/2026
    seasons = []
    for i in range(2016, 2026):
        szn = load_season(f"data/premierLeague/prem_{i % 100}{(i + 1) % 100}.csv")
        szn["Season"] = f"{i}/{i + 1}"
        seasons.append(szn)

    # Combine all matches from ten seasons into one dataframe
    matches = pd.concat(seasons, ignore_index=True)

    # Premier League standings for most recent season
    print(f"{seasons[-1]['Season'].iloc[0]} Standings:")
    print(league_table(seasons[-1]))
    print()

    # Rate every match, plot elo with respect to time of the Big Six
    rated = run_elo(matches)
    print("Recent season matches:")
    print(rated[["Season", "Date", "HomeTeam", "AwayTeam", "FTR", "HomeElo", "AwayElo"]].tail().to_string(index=False))
    plot_ratings(rated, ["Arsenal", "Chelsea", "Liverpool", "Man City", "Man United", "Tottenham"])

if __name__ == "__main__":
    main()