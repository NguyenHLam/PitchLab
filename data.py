import pandas as pd

COLUMNS = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]


def load_season(path: str) -> pd.DataFrame:
    """Return one season's matches, cleaned and sorted by date."""
    
    raise NotImplementedError


def league_table(matches: pd.DataFrame) -> pd.DataFrame:
    """Return the table: Team, Played, W, D, L, GF, GA, GD, Points."""
    
    raise NotImplementedError
