# PitchLab
PitchLab is an association football project composed with Python and C++ with two programs:
the Match Predictor & Season Simulator and the Expected Goals (xG) Model

## Match Predictor & Season Simulator

Program that rates teams, predicts match results and simulates seasons. For now, all files will be designed to analyze England's Premier League
seasons from 2016 to 2025. Expansion to other European leagues is planned.

### Contents

| File | Description | Status |
| --- | --- | --- |
| `main.py` | Entry point. Loads a season, prints the first matches and the league table. Later stages get called from here. | IN PROGRESS |
| `data.py` | `load_season` cleans one season's CSV; `league_table` builds standings from the results. | COMPLETE |
| `elo.py` | Calculates expected scores, updates ratings match-by-match and plots them over time. | COMPLETE |
| `model.py` | Fits the Poisson goals model, turns expected goals into scoreline and win/draw/loss probabilities, and scores them with log loss. | IN PROGRESS |
| `simulate.py` | Simulates a season many times to estimate title, top-four and relgation chances. | PLANNED |
| `simulator.cpp` | C++ version of the simulator for comparing speed with Python. | PLANNED |

## xG Model

(PLANNED). A model that estimates the chance of each shot being scored from various competitions, including UEFA Euros, League matches, and FIFA World Cups. The 
program will explore shot locations and engineer features, train logistic regression, then tree-based models and check log loss and calibration, connect it to 
the predictor by estimating team attack and defence strength from xG and test whether this predicts better than using goals alone. The open data covers only 
selected competitions and seasons, so the comparison must use a season available in both data sources.

## Setup (Windows)

**Match Predictor & Season Simulator.** Match results come from [football-data.co.uk](https://www.football-data.co.uk). For now, programs are designed for 
Premier League data, with tests being performed from the 2016/2017 season to the 2025/2026 season. Due to intellectual property rights concerns, the `data/` 
folder is not provided; please download from the above website the Premier League file (`E0.csv`) for each season and save it in a `data/premierLeague` folder. 
Rename the file by season; for example, `prem_2324.csv` is the 2023/2024 season. Expansion to La Liga, Bundesliga, Serie A, and Ligue 1 is planned.

**xG Model.** Competition data comes from [StatsBomb Open Data](https://github.com/statsbomb/open-data). No external downloads are necessary, data will be 
provided within the files via `import`.

Python files require at least Python 3.10 and libraries specified in `requirements.txt`, namely NumPy, Pandas, Matplotlib and Sckit-Learn. 

```bash
python -m venv .venv
source .venv\Scripts\activate
pip install -r requirements.txt
python3 main.py
```

C++ files require at least C++17 compiler.

```bash
g++ -O2 simulator.cpp -o simulator
./simulator
```