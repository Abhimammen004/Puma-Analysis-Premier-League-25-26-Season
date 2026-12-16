# Premier League 2025-26: Player, Team and Kit Brand Analysis

Which players and clubs stand out after 31 gameweeks, which teams scored more or less than their chances suggested, and where does PUMA sit among kit brands?

**Live dashboard:** [View on Tableau Public](PASTE-YOUR-TABLEAU-LINK-HERE)

## Data

- 517 players, 20 clubs, 99 columns
- Covers the 2025-26 season up to gameweek 31
- Source: [add data source name and link]
- Kit brands added by hand from public web lists (club to supplier). Please check against club websites.

## Key findings

- **Top scorer:** Erling Haaland (22 goals), ahead of Igor Thiago (19).
- **Top creator:** Bruno Fernandes (16 assists), double the next best (8). He also has the highest rating (7.55, minimum 900 minutes).
- **Biggest shortfall:** Crystal Palace scored 33 goals from 48.9 expected goals (xG), a gap of 15.9.
- **Above expectation:** Manchester City and Tottenham each scored 5.4 goals more than their xG.
- **PUMA view:** Manchester City is the only PUMA-kit club in this data. It scored 69 of 811 league goals (8.5%) and has 119 goals + assists.

## Files

- `PLTEST.ipynb`: Python analysis (pandas, Matplotlib, Seaborn)
- CSV file: player data
- `PL2526_PUMA.twbx`: Tableau workbook with the dashboard

## Limits

- Team totals are added up from player records. Own goals are not counted, and a player who moved mid-season has all numbers under one club (for example, Semenyo's goals before joining Manchester City).
- Kit brand is the club's supplier, not a player's personal boot sponsor.
- Only one club wears PUMA, so this cannot judge the brand.
- This describes past performance. It does not predict results.
- xG gaps over part of a season can be due to chance.

## How to run

1. Install: `pip install pandas numpy matplotlib seaborn jupyter`
2. Keep the CSV file in the same folder as the notebook.
3. Open the notebook and run all cells.

## Tools

Python, pandas, Matplotlib, Seaborn, Tableau Public
