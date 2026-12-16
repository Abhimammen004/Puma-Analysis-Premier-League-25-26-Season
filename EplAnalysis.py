"""
Premier League 2025-26 (to gameweek 31): player, team and kit brand analysis.

Files needed in the same folder:
    PumaPL2526.csv    player data (Player, Team, Position, Minutes, Goals,
                      Assists, Expected Goals, Rating)
  Kit Brands of Teams in EPL.csv    one row per club: Team, Kit Brand

Run:  python pl_analysis.py
Needs: pip install pandas matplotlib
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")                      # save charts as files, no pop-up window
import matplotlib.pyplot as plt

# ---------------------------------------------------------------- 1. LOAD
players = pd.read_csv("PumaPL2526.csv", encoding="utf-8-sig")
kits = pd.read_csv("Kit Brands of Teams in EPL.csv")
df = players.merge(kits, on="Team", how="left", validate="many_to_one")

# Checks: stop early if the data is not what we expect
assert len(df) == len(players), "Merge changed the number of players"
assert df["Kit Brand"].notna().all(), f"Missing kit brand: {df[df['Kit Brand'].isna()].Team.unique()}"
assert df["Team"].nunique() == 20, "Expected 20 clubs"

# 86 players have no xG value. They have no shots, so xG is 0 (checked in the raw data).
df["Expected Goals"] = df["Expected Goals"].fillna(0)
df["G+A"] = df["Goals"] + df["Assists"]
df["Goals - xG"] = df["Goals"] - df["Expected Goals"]

# ------------------------------------------------------------- 2. FINDINGS
top_scorer = df.loc[df["Goals"].idxmax()]
top_creator = df.loc[df["Assists"].idxmax()]
best_rated = df[df["Minutes"] >= 900].nlargest(1, "Rating").iloc[0]

teams = df.groupby("Team").agg(goals=("Goals", "sum"), xg=("Expected Goals", "sum"),
                               brand=("Kit Brand", "first"))
teams["gap"] = teams["goals"] - teams["xg"]
teams = teams.sort_values("gap")

brands = (df.groupby("Kit Brand")
            .agg(clubs=("Team", "nunique"), ga=("G+A", "sum"))
            .assign(per_club=lambda t: t["ga"] / t["clubs"])
            .sort_values("ga"))

total_goals = df["Goals"].sum()
puma_goals = df.loc[df["Kit Brand"] == "PUMA", "Goals"].sum()
puma_ga = brands.loc["PUMA", "ga"]
club_ga = df.groupby("Team")["G+A"].sum().sort_values(ascending=False)
assert club_ga.index[0] == "Manchester City"      # the note below says City leads
second_club, second_ga = club_ga.index[1], club_ga.iloc[1]

print(f"{len(df)} players | {df['Team'].nunique()} clubs | {total_goals} goals")
print(f"Top scorer : {top_scorer.Player} ({top_scorer.Goals})")
print(f"Top creator: {top_creator.Player} ({top_creator.Assists})")
print(f"Best rated : {best_rated.Player} ({best_rated.Rating:.2f}, 900+ minutes)")
print(f"Biggest shortfall: {teams.index[0]} ({abs(teams['gap'].iloc[0]):.1f} goals below xG)")
print(f"PUMA-kit club: {puma_goals} of {total_goals} goals ({puma_goals / total_goals:.1%})")

# ---------------------------------------------------------------- 3. DESIGN
RED, GREY, INK, LIGHT = "#d5001c", "#b8bcc4", "#1b1f2a", "#f5f6f8"
BLUE, ORANGE = "#2f6fb0", "#f0a030"
POS_COLORS = {"Forward": "#d5001c", "Midfielder": "#2f6fb0",
              "Defender": "#3a9d6e", "Goalkeeper": "#8a8f98"}
plt.rcParams.update({
    "font.family": "DejaVu Sans", "axes.facecolor": "white", "figure.facecolor": LIGHT,
    "axes.edgecolor": "#cfd3da", "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.titlesize": 12.5, "axes.titlecolor": INK,
    "axes.titlelocation": "left", "axes.labelcolor": INK, "xtick.color": INK,
    "ytick.color": INK, "axes.grid": True, "grid.color": "#e6e8ec",
    "axes.axisbelow": True,
})

def top_players(ax):
    t = df.nlargest(10, ["G+A", "Goals"])[::-1]
    ax.grid(axis="y", visible=False)
    ax.barh(t["Player"], t["Goals"], color=BLUE, label="Goals")
    ax.barh(t["Player"], t["Assists"], left=t["Goals"], color=ORANGE, label="Assists")
    for y, (total, team) in enumerate(zip(t["G+A"], t["Team"])):
        ax.text(total + 0.4, y, f"{total}", va="center", fontsize=9, 
                color=RED if team == "Manchester City" else INK,
                fontweight="bold" if team == "Manchester City" else "normal")
    ax.set_title("Top 10 players by goals + assists (red number = PUMA club)")
    ax.legend(frameon=False, loc="lower right")
    ax.set_xlim(0, t["G+A"].max() * 1.12)

def brand_battle(ax):
    ax.grid(axis="y", visible=False)
    colors = [RED if b == "PUMA" else GREY for b in brands.index]
    ax.barh(brands.index, brands["ga"], color=colors)
    for y, (v, n) in enumerate(zip(brands["ga"], brands["clubs"])):
        ax.text(v + 6, y, f"{v}  ({n} club{'s' if n > 1 else ''})", va="center", fontsize=9)
    ax.set_xlim(0, brands["ga"].max() * 1.25)
    ax.set_title("Goals + assists by kit brand (PUMA in red)")

def team_finishing(ax):
    ax.grid(axis="y", visible=False)
    colors = [RED if b == "PUMA" else (GREY if v < 0 else "#3a9d6e")
              for b, v in zip(teams["brand"], teams["gap"])]
    ax.barh(teams.index, teams["gap"], color=colors)
    ax.axvline(0, color=INK, lw=0.8)
    ax.set_title("Goals minus expected goals (xG), by club")
    ax.set_xlabel("Negative = scored fewer goals than the chances suggested")

def player_map(ax):
    for pos, g in df.groupby("Position"):
        ax.scatter(g["Goals"], g["Assists"], s=g["Minutes"] / 12, alpha=0.55,
                   color=POS_COLORS[pos], label=pos, edgecolor="white", linewidth=0.5)
    offsets = {"Erling Haaland": (-8, 8), "Bruno Fernandes": (8, 0),
               "Igor Thiago": (-6, -14), "Antoine Semenyo": (8, 4)}
    for name, (dx, dy) in offsets.items():
        r = df[df["Player"] == name].iloc[0]
        ax.annotate(name, (r.Goals, r.Assists), xytext=(dx, dy), textcoords="offset points",
                    fontsize=9, fontweight="bold", ha="right" if dx < 0 else "left")
    ax.set_xlabel("Goals"); ax.set_ylabel("Assists")
    ax.set_title("Goals vs assists (bigger dot = more minutes)")
    ax.legend(frameon=False, markerscale=0.5, loc="upper right")

def clinical_finishers(ax):
    f = df[df["Minutes"] >= 900].sort_values("Goals - xG")
    t = pd.concat([f.head(6), f.tail(6)])
    ax.grid(axis="y", visible=False)
    ax.barh(t["Player"], t["Goals - xG"], color=["#c0392b" if v < 0 else "#3a9d6e" for v in t["Goals - xG"]])
    ax.axvline(0, color=INK, lw=0.8)
    ax.set_title("Players above and below xG (900+ minutes)")
    ax.set_xlabel("Goals minus expected goals")

CHARTS = [("top_players", top_players, (8, 5.2)), ("kit_brands", brand_battle, (8, 5.2)),
          ("team_finishing", team_finishing, (8, 6.4)), ("player_map", player_map, (8, 5.6)),
          ("clinical_finishers", clinical_finishers, (8, 5.2))]

# ----------------------------------------------------------- 4. SAVE CHARTS
for name, fn, size in CHARTS:
    fig, ax = plt.subplots(figsize=size)
    fn(ax)
    fig.tight_layout()
    fig.savefig(f"chart_{name}.png", dpi=140)
    plt.close(fig)

# ------------------------------------------------------ 5. DASHBOARD IMAGE
fig = plt.figure(figsize=(17, 16.5))
fig.suptitle("Premier League 2025-26 (to gameweek 31): who stands out? A PUMA view",
             x=0.03, ha="left", fontsize=20, fontweight="bold", color=INK, y=0.985)

kpis = [(f"{top_scorer.Goals}", f"{top_scorer.Player}\ntop scorer"),
        (f"{top_creator.Assists}", f"{top_creator.Player}\ntop creator"),
        (f"{puma_goals}", f"goals by the PUMA club\n({puma_goals / total_goals:.1%} of {total_goals})"),
        (f"{abs(teams['gap'].iloc[0]):.1f}", f"{teams.index[0]}: goals\nbelow expected")]
for i, (big, small) in enumerate(kpis):
    a = fig.add_axes([0.03 + i * 0.2425, 0.885, 0.225, 0.06])
    a.set_axis_off()
    a.add_patch(plt.Rectangle((0, 0), 1, 1, transform=a.transAxes, color="white",
                              ec="#cfd3da", lw=1))
    a.text(0.06, 0.5, big, fontsize=27, fontweight="bold", color=RED, va="center",
           transform=a.transAxes)
    a.text(0.34, 0.5, small, fontsize=10.5, color=INK, va="center", transform=a.transAxes)

grid = fig.add_gridspec(3, 2, left=0.17, right=0.97, top=0.85, bottom=0.07,
                        hspace=0.34, wspace=0.55)
for (name, fn, _), slot in zip(CHARTS, [grid[0, 0], grid[0, 1], grid[1, 0], grid[1, 1], grid[2, 0]]):
    fn(fig.add_subplot(slot))

note = fig.add_subplot(grid[2, 1]); note.set_axis_off()
note.text(0, 1, "So what for PUMA?", fontsize=13, fontweight="bold", color=INK, va="top")
note.text(0, 0.88,
          f"- Manchester City is the only PUMA-kit club of 20.\n"
          f"  It has {puma_ga} goals + assists, the most of any club\n"
          f"  (next: {second_club} {second_ga}). Adidas clubs average\n"
          f"  {brands.loc['Adidas','per_club']:.0f}, Nike {brands.loc['Nike','per_club']:.0f}.\n\n"
          f"- Haaland and Semenyo lead City. Semenyo's 19 include\n  games before he joined, so City's lead is smaller.\n\n"
          f"- Next: check boot sponsors, fan following and cost.\n\n"
          f"Limits: kit brand is the club's supplier, not a player's\npersonal sponsor. One club cannot judge a brand.\n"
          f"Team totals are summed from player records.",
          fontsize=10.5, color=INK, va="top", linespacing=1.45)
fig.text(0.03, 0.02, "Data: PumaPL2526.csv (517 players). Kit brands: kit_brands.csv, added by hand from public lists.",
         fontsize=9, color="#6b7280")
fig.savefig("dashboard.png", dpi=120)
plt.close(fig)
print("Saved dashboard.png and 5 chart_*.png files.")
