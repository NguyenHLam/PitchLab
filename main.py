import pandas as pd
from data import load_season, league_table

def main():
    seasons = []
    for i in range(2016, 2026):
        szn = load_season(f"data/premierLeague/prem_{i % 100}{(i + 1) % 100}.csv")
        szn["Season"] = f"{i}/{i + 1}"
        seasons.append(szn)

    matches = pd.concat(seasons, ignore_index=True)

if __name__ == "__main__":
    main()