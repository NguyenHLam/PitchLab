import pandas as pd

COLUMNS = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]

def load_season(path: str) -> pd.DataFrame:
    """ Return one season's matches, cleaned and sorted by date. """

    matches = pd.read_csv(path)
    matches = matches[COLUMNS].dropna()
    matches["Date"] = pd.to_datetime(matches["Date"], dayfirst=True)
    matches = matches.sort_values(by="Date")
    return matches


def league_table(matches: pd.DataFrame) -> pd.DataFrame:
    """ Return the table: Team, Played, W, D, L, GF, GA, GD, Points. """

    CLUBS = []
    for i in matches.itertuples():
        if (i.HomeTeam not in CLUBS):
            CLUBS.append(i.HomeTeam)
        if (len(CLUBS) == 20):
            break
    
    table = pd.DataFrame(
        [[0]*9]*20,
        columns=["Team","Played","W","D","L","GF","GA","GD","Points"],
        index=CLUBS
    )

    table["Team"] = CLUBS
    for i in matches.itertuples():
        match i.FTR:
            case 'H':
                table.loc[i.HomeTeam,"Team"] = i.HomeTeam
                table.loc[i.HomeTeam,["Played","W"]] += 1
                table.loc[i.HomeTeam,"GF"] += i.FTHG
                table.loc[i.HomeTeam,"GA"] += i.FTAG
                table.loc[i.HomeTeam,"Points"] += 3

                table.loc[i.AwayTeam,"Team"] = i.AwayTeam
                table.loc[i.AwayTeam,["Played","L"]] += 1
                table.loc[i.AwayTeam,"GF"] += i.FTAG
                table.loc[i.AwayTeam,"GA"] += i.FTHG

            case 'A':
                table.loc[i.AwayTeam,"Team"] = i.AwayTeam
                table.loc[i.AwayTeam,["Played","W"]] += 1
                table.loc[i.AwayTeam,"GF"] += i.FTAG
                table.loc[i.AwayTeam,"GA"] += i.FTHG
                table.loc[i.AwayTeam,"Points"] += 3

                table.loc[i.HomeTeam,"Team"] = i.HomeTeam
                table.loc[i.HomeTeam,["Played","L"]] += 1
                table.loc[i.HomeTeam,"GF"] += i.FTHG
                table.loc[i.HomeTeam,"GA"] += i.FTAG

            case 'D':
                table.loc[i.HomeTeam,"Team"] = i.HomeTeam
                table.loc[i.HomeTeam,["Played","D"]] += 1
                table.loc[i.HomeTeam,"GF"] += i.FTHG
                table.loc[i.HomeTeam,"GA"] += i.FTAG
                table.loc[i.HomeTeam,"Points"] += 1

                table.loc[i.AwayTeam,"Team"] = i.AwayTeam
                table.loc[i.AwayTeam,["Played","D"]] += 1
                table.loc[i.AwayTeam,"GF"] += i.FTAG
                table.loc[i.AwayTeam,"GA"] += i.FTHG
                table.loc[i.AwayTeam,"Points"] += 1

    table["GD"] = table["GF"] - table["GA"]
    table = table.sort_values(by=["Points","GD","GF"], ascending=False)
    table.index = range(1,21)

    return table