# Premier League 2025-26: Player, Team and Kit Brand Analysis (PUMA view)

Which players and clubs stand out after 31 gameweeks, which teams scored more or less than their chances suggested, and where does PUMA sit among kit brands?

**Tableau dashboard:** [View on Tableau Public]([PASTE-YOUR-TABLEAU-LINK-HERE](https://public.tableau.com/app/profile/abhishek.mathew4132/viz/PL2526/Dashboard?publish=yes))

Link:https://public.tableau.com/app/profile/abhishek.mathew4132/viz/PL2526/Dashboard?publish=yes

![Python dashboard](Premeir%20League%202526%20Analysis%20Dashboard.png)

## Data

- `PumaPL2526.csv`: 517 players from 20 clubs, with Player, Team, Position, Minutes, Goals, Assists, Expected Goals and Rating
- Covers the 2025-26 season up to gameweek 31
- Source: [add data source name and link]
- `Kit Brands of Teams in EPL.csv`: each club's kit supplier, added by hand from public web lists. Please check against club websites.

## Key findings

- **Top scorer:** Erling Haaland (22 goals), ahead of Igor Thiago (19).
- **Top creator:** Bruno Fernandes (16 assists), double the next best (8). He also has the highest rating (7.55, minimum 900 minutes).
- **Biggest shortfall:** Crystal Palace scored 15.9 goals fewer than their expected goals (xG).
- **Above expectation:** Manchester City and Tottenham each scored 5.4 goals more than their xG.
- **PUMA view:** Manchester City is the only PUMA-kit club of 20. Players listed at Manchester City account for 69 goals in this dataset (8.5% of 811) and 119 goals + assists, the most of any club (Arsenal is next with 100). Team totals are summed from player records, so they can differ from league tables.

## Files

- `EplAnalysis.py`: Python analysis (pandas, Matplotlib). Prints findings and saves the charts.
- `Puma Analysis of English Premier League 2526 Season.twbx`: Tableau workbook
- PNG files: charts and dashboard screenshots

## Limits

- Team totals are added up from player records. Own goals are not counted, and a player who moved mid-season has all numbers under one club (for example, Semenyo's goals before joining Manchester City).
- Kit brand is the club's supplier, not a player's personal boot sponsor.
- Only one club wears PUMA, so this cannot judge the brand.
- This describes past performance. It does not predict results.
- xG gaps over part of a season can be due to chance.

## How to run

1. Install: `pip install pandas matplotlib`
2. Keep `EplAnalysis.py`, `PumaPL2526.csv` and `Kit Brands of Teams in EPL.csv` in the same folder.
3. Run: `python EplAnalysis.py`

## Tools

Python, pandas, Matplotlib, Tableau Public

