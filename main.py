from data import load_season, league_table

def main():
    matches = load_season("data/premierLeague/prem_2526.csv")
    print(matches.head())
    print(league_table(matches))

if __name__ == "__main__":
    main()