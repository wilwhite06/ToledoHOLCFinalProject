"""Rebuild the five figures from the CSV and GeoJSON files in data/.
Run with python Toledo_Charts.py from the extracted project. Requires pandas and matplotlib.
"""
# %% Load the local files. The input files are next to the script in the data folder.
from pathlib import Path
import json
import math
import pandas as pd
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
data = root / "data"
out = root / "figures"
out.mkdir(exist_ok=True)
forms = pd.read_csv(data / "toledo_forms.csv").set_index("Form")
original = pd.read_csv(data / "toledo_holc.csv")
original.index = original["Grade"] + original["Area_ID"].astype(str)
labels = pd.read_csv(data / "map_labels.csv").set_index("Form")
shapes = json.loads((data / "toledo_display.geojson").read_text(encoding="utf-8"))
survey = pd.read_csv(data / "survey_2021.csv").set_index("Place")

grades = ["A", "B", "C", "D"]
colors = dict(A="#498367", B="#4878A2", C="#D4A32B", D="#BA5144")
ink, muted, rule = "#182F3C", "#48616B", "#D8E2E2"

def finish(fig, filename):
    fig.savefig(out / filename, dpi=220, bbox_inches="tight",
                facecolor="white", pad_inches=0.12)
    plt.close(fig)
    print(f"Saved {filename}")

# %% Draw the residential map and label the examples
# Figure 1. Use the grade of each residential form to color its map area.
fig, ax = plt.subplots(figsize=(10.4, 6.25))
# Each map outline shares an ID with exactly one row in the spreadsheet.
for feature in shapes["features"]:
    area = feature["properties"]["Form"]
    grade = forms.loc[area, "Grade"]
    for i, ring in enumerate(feature["geometry"]["coordinates"]):
        # Inner rings are holes. White space also includes ungraded land.
        x, y = zip(*ring)
        ax.fill(x, y, color=colors[grade] if i == 0 else "white",
                edgecolor="white", linewidth=0.62, zorder=1)
# Correct the longitude scale at the latitude of Toledo. North is up.
ax.set_aspect(1 / math.cos(math.radians(41.65)))
ax.set(xlim=(-83.681, -83.430), ylim=(41.568, 41.742))
ax.axis("off")
# Use the archive's label positions to point out examples discussed in the text.
offsets = {"A8": (-32, 16), "B5": (-30, -13), "C18": (-6, 25),
           "C22": (-31, -20), "C27": (22, -26), "D8": (24, 22)}
for area, offset in offsets.items():
    point = labels.loc[area, ["Longitude", "Latitude"]]
    ax.scatter(*point, s=36, color=ink, edgecolor="white", zorder=3)
    ax.annotate(area, point, xytext=offset, textcoords="offset points",
                ha="center", va="center", color="white", weight="bold", size=10,
                bbox=dict(boxstyle="round,pad=0.32", fc=ink, ec="white", lw=0.7),
                arrowprops=dict(arrowstyle="-", color=ink, lw=1.1))
# Place a legend outside the map so it never covers an area.
ax.set_position([0.00, 0.06, 0.66, 0.88])
names = ["Best", "Still Desirable", "Definitely Declining", "Hazardous"]
fig.text(.682, .828, "HOLC GRADE", weight="bold", color=muted, size=10)
totals = forms.groupby("Grade").size()
for i, (g, name) in enumerate(zip(grades, names)):
    y = .748 - i * .138
    fig.text(.685, y, g, size=11, weight="bold", color=ink if g == "C" else "white",
             bbox=dict(boxstyle="round,pad=0.37", fc=colors[g], ec="none"))
    fig.text(.735, y, name, size=11.4, color=ink, weight="bold")
    fig.text(.735, y - .047, f"{totals[g]} areas", size=10.4, color=muted)
fig.text(.683, .171, "North is up. Labels point to\nexamples in the text.",
         size=10, color=muted, linespacing=1.48)
fig.text(.015, .015, "Source  /  Mapping Inequality, University of Richmond  ·  Generalized residential areas  ·  CC BY-NC 2.5",
         size=9.1, color=muted)
finish(fig, "01_toledo_map.png")

# %% Calculate and plot the share of each grade that mentioned a topic
# Start with the completed responses. B11 is blank, so B has 21 usable forms.
fields = ["Industry_1c", "Housing_1c", "Black_1c", "Foreign_1c"]
answered = forms.dropna(subset=fields)
n = answered.groupby("Grade").size()

# Each 1 represents one form. Add those marks, then divide by that grade's total.
counts = answered.groupby("Grade")[fields].sum().astype(int)
pct = counts.div(n, axis="index") * 100

# Figure 2. Compare shares within each grade on the same 0–100% scale.
titles = ["Industry or railroads", "Housing or infrastructure",
          "Explicit reference to Black residents", "Residents described as “foreign”"]
fig, axes = plt.subplots(2, 2, figsize=(11, 6.1))
fig.subplots_adjust(left=.045, right=.985, top=.885, bottom=.10, hspace=.67, wspace=.18)
# Use a separate panel for each topic so shares can be read across grades.
for ax, field, title in zip(axes.flat, fields, titles):
    ax.set_title(title, loc="left", color=ink, pad=12, size=12.2, weight="bold")
    for row, grade in enumerate(grades):
        share = pct.loc[grade, field]
        k = counts.loc[grade, field]
        ax.barh(row, share, height=.53, color=colors[grade], zorder=2)
        label = f"{k}/{n[grade]}   {share:.1f}%"
        ax.text(share + 1.8, row, label, va="center", size=10.1, color=ink)
    ax.set(yticks=range(4), yticklabels=grades, ylim=(3.55, -.56), xlim=(0,100))
    ax.set_xticks([0,25,50,75,100], ["0%", "25%", "50%", "75%", "100%"])
    ax.tick_params(axis="both", length=0, pad=6, colors=muted, labelsize=9.5)
    for tick in ax.get_yticklabels():
        tick.set_fontweight("bold")
    ax.grid(axis="x", color=rule, lw=.75, zorder=0)
    ax.spines[:].set_visible(False)
finish(fig, "02_drawbacks_by_grade.png")

# %% Trace the seven original flags to sections 1c and 5
# Figure 3. Follow the original seven flags back to the two separate fields.
# Filter the original spreadsheet first, then read those same IDs in the revised table.
original_flags = original[original["Race"] == 1]
flagged = forms.loc[original_flags.index].copy()

# Context is a brief paraphrase of the other items in section 1c.
context = {"C16":"Industrial zoning and age", "C18":"Industry and traffic noise",
           "C24":"Railroad smoke and noise", "C27":"Narrow streets and rail smoke",
           "D2":"Older, lower-priced houses", "D3":"Unpaved streets and a railroad",
           "D8":"Poor maintenance"}
columns = ["Black_1c", "Foreign_1c", "Black_5"]
headings = ["Black residents", "“Foreign”", "Black residents"]
positions = [2.53, 4.46, 6.64]
fig, ax = plt.subplots(figsize=(10.9, 4.85))
ax.set(xlim=(0,12.5), ylim=(7.10,-1.92))
ax.axis("off")
for x, left, right, group in [(3.50,1.45,5.48,"1c   /   DRAWBACKS"),
                              (6.64,5.71,7.59,"5   /   REMARKS")]:
    ax.text(x,-1.47,group,ha="center",color=muted,size=9.5,weight="bold")
    ax.hlines(-1.29,left,right,color=muted,lw=.9)
for x, heading in zip(positions, headings):
    ax.text(x,-.78,heading,ha="center",va="center",color=ink,size=10.6,weight="bold")
ax.text(.16,-.78,"Area",va="center",color=ink,size=10.6,weight="bold")
ax.text(7.98,-.78,"Other concerns in 1c",va="center",color=ink,size=10.6,weight="bold")
# For each original entry, put a dot only in the fields that contain the reference.
for row, (area, record) in enumerate(flagged.iterrows()):
    y = row + .37
    ax.axhspan(y-.50,y+.50,color="#F0F5F5" if row%2==0 else "white",lw=0)
    ax.text(.18,y,area,weight="bold",size=11.3,color=ink,va="center")
    ax.text(7.98,y,context[area],va="center",size=10.7,color=ink)
    for x, field in zip(positions, columns):
        if record[field] == 1:
            ax.scatter(x,y,s=118,color="#16695F",zorder=3)
        else:
            ax.plot([x-.085,x+.085],[y,y],color="#93A5AA",lw=1.3)
ax.hlines([-.13,3.87,6.87],0,12.48,color="#B7C8CA",lw=.95)
finish(fig, "03_seven_forms.png")

# %% Recreate the original grouped bar chart from the 44-row spreadsheet
# Each row is one of the 44 original forms. A 1 means the column was marked.
old_fields = ["Race", "Industry_Railroads", "Housing_Infrastructure"]
# A sum of 1s counts marked forms. The size of a grade is the denominator.
old_counts = original.groupby("Grade")[old_fields].sum()
old_n = original.groupby("Grade").size()
old_percent = old_counts.div(old_n, axis="index") * 100

# Turn the table sideways so the bars for C and D sit next to each other.
ax = old_percent.T.plot.bar(figsize=(9.4, 4.35), width=0.68, rot=0,
                            color=[colors["C"], colors["D"]])
ax.set_xticks([0, 1, 2], ["Original “Race” column", "Industry or railroads",
                          "Housing or infrastructure"])
ax.set_ylim(0, 100)
ax.set_yticks(range(0, 101, 20), [f"{x}%" for x in range(0, 101, 20)])
ax.set_ylabel("Share of forms marked")
ax.set_xlabel("")
ax.set_axisbelow(True)
ax.grid(axis="y", color="#E8EEEE")
ax.spines[:].set_visible(False)
ax.tick_params(length=0, pad=7, colors=ink)
ax.legend(["C  (35 forms)", "D  (9 forms)"], frameon=False, ncol=2, loc="upper left")

# Label each bar with its count as well as its percentage.
for bars, grade in zip(ax.containers, ["C", "D"]):
    labels_above = []
    for field in old_fields:
        k = old_counts.loc[grade, field]
        rate = old_percent.loc[grade, field]
        labels_above.append(f"{rate:.1f}%\n{k}/{old_n[grade]}")
    ax.bar_label(bars, labels=labels_above, padding=4, color=ink, fontsize=9.6)
finish(ax.figure, "04_original_grades.png")

# %% Compare the two versions of each entry in a compact heatmap
# Match forms by their IDs, then put corresponding topics in the same order.
from matplotlib.colors import ListedColormap
before = original[old_fields]
after = forms.loc[before.index, ["Black_1c", "Industry_1c", "Housing_1c"]].copy()
# Align the column labels for subtraction. The first comparison tests a narrower definition.
after.columns = before.columns

# Subtracting the two binary codes gives +1 for a new mark and −1 for a removed mark.
# Use 2 to separate marks kept in both versions from entries left unmarked in both.
change = after - before
change[(before == 1) & (after == 1)] = 2
palette = ListedColormap(["#F2BD83", "#EAF0EF", "#79C6B0", "#255267"])
marks = {-1: "−", 0: "", 1: "+", 2: "•"}

# Two short rows of 22 area labels keep all 44 forms readable.
fig, axes = plt.subplots(2, 1, figsize=(11.2, 4.15))
fig.subplots_adjust(hspace=0.74, bottom=0.20)
for ax, block in zip(axes, [change.iloc[:22], change.iloc[22:]]):
    ax.imshow(block.T, cmap=palette, vmin=-1, vmax=2, aspect="auto",
              interpolation="nearest")
    ax.set_xticks(range(len(block)), block.index, fontsize=9.4)
    ax.set_yticks([0, 1, 2], ["Residents*", "Industry or railroads", "Housing or infrastructure"])
    ax.tick_params(length=0, pad=7, colors=ink)
    ax.spines[:].set_visible(False)
    for col, area in enumerate(block.index):
        ax.axvline(col - 0.5, color=ink if area == "D1" else "white", lw=1.5)
        for row, code in enumerate(block.loc[area]):
            ax.text(col, row, marks[code], ha="center", va="center",
                    color="white" if code == 2 else ink, weight="bold", fontsize=14)
    for y in [0.5, 1.5]:
        ax.axhline(y, color="white", lw=1.5)

fig.text(.448, .006, "•  Marked in both        +  Revised only        −  Original only        Empty square = neither",
         ha="center", color=ink, size=10.8)
finish(fig, "05_coding_changes.png")
