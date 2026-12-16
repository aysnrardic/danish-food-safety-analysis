"""Behind the Smiley: script version of the ReDI final group project notebook.
Run from the repository with: python src/food_safety_analysis.py
"""

# Step 1 - Load and explore the dataset

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

project_root = Path(__file__).resolve().parent.parent

visualizations = project_root / "visualizations"
visualizations.mkdir(exist_ok=True)

df = pd.read_excel(
    project_root / "data" / "Smileydata.xlsx",
    sheet_name="Til_smiley.Excel_XML"
)

print("Dataset shape:", df.shape)

df.info()

# Step 2 - Filter grocery stores

grocery = df[df["Smileybranche"] == "Dagligvareforretninger"].copy()

print("Total grocery store records:", len(grocery))

# Step 3 - Select four supermarket brands

names = grocery["Virksomhed"]

netto = names.str.contains("Netto", case=False, na=False) & (names != "Nettofest.dk")
rema = names.str.contains("REMA 1000", case=False, na=False)
lidl = names.str.contains("Lidl", case=False, na=False)
discount365 = (
    names.str.contains("365discount", case=False, na=False)
    | names.str.contains("Coop 365", case=False, na=False)
    | names.str.contains("365 discount", case=False, na=False)
)

discount = grocery[netto | rema | lidl | discount365].copy()

print("Total selected records:", len(discount))

# Step 4 - Identify supermarket brands

discount["brand"] = ""

discount.loc[netto, "brand"] = "Netto"
discount.loc[rema, "brand"] = "REMA 1000"
discount.loc[lidl, "brand"] = "Lidl"
discount.loc[discount365, "brand"] = "365discount"

print(discount["brand"].value_counts())

# Step 5 - Check missing inspection results

result_cols = [
    "Seneste kontrol resultat",
    "Næstseneste kontrol resultat",
    "Tredjeseneste kontrol resultat",
    "Fjerdeseneste kontrol resultat"
]

print(discount[result_cols].isna().sum())

# Step 5.2 - Check inspection result values

for col in result_cols:
    print(col)
    print(discount[col].unique())

# Step 6.1 - Check missing and duplicate IDs

print("Missing IDs:", discount["ID-nummer"].isna().sum())

print("Duplicate IDs:", discount["ID-nummer"].dropna().duplicated().sum())

# Step 6.2 - Check inspection date order

print("Latest and second latest:",
      (discount["Seneste kontrol dato"] < discount["Næstseneste kontrol dato"]).sum())

print("Second and third latest:",
      (discount["Næstseneste kontrol dato"] < discount["Tredjeseneste kontrol dato"]).sum())

print("Third and fourth latest:",
      (discount["Tredjeseneste kontrol dato"] < discount["Fjerdeseneste kontrol dato"]).sum())

# Step 7.1 - Compare inspection results


discount["available_results"] = discount[result_cols].count(axis=1)

discount["no_remarks"] = (discount[result_cols] == 1).sum(axis=1)

print(discount[["brand", "available_results", "no_remarks"]].head())

# Step 7.2 - Compare supermarket chains

results_by_brand = discount.groupby("brand")[
    ["available_results", "no_remarks"]
].sum()

results_by_brand["percentage"] = (
    results_by_brand["no_remarks"] /
    results_by_brand["available_results"] * 100
).round(1)

print(results_by_brand)

# Step 7.3 - Create a bar chart

percentages = results_by_brand["percentage"].sort_values(ascending=False)

colors = ["lightgrey"] * len(percentages)
colors[0] = "#007953"

fig, ax = plt.subplots(figsize=(8, 4))

percentages.plot(kind="bar", ax=ax, color=colors, rot=0)

ax.set_title("All four chains have over 90% of inspections without remarks")
ax.set_xlabel("Supermarket chain")
ax.set_ylabel("Inspections without remarks (%)")
ax.set_ylim(0, 100)

ax.spines[["top", "right"]].set_visible(False)
ax.bar_label(ax.containers[0])

fig.savefig(visualizations / "rq1_results.png", dpi=200, bbox_inches="tight")

plt.close(fig)

# Step 8 - Count negative inspection results

discount["negative_results"] = discount[result_cols].isin([2, 3, 4]).sum(axis=1)

print(discount[["brand", "available_results", "negative_results"]].head())

# Select records with four available results

complete_records = discount[discount["available_results"] == 4]

# Count negative results for each supermarket chain

print(complete_records.groupby("brand")["negative_results"].value_counts())

# Step 8.6 - Percentage of repeated negative results

repeated_records = complete_records[complete_records["negative_results"] >= 2]

total_by_brand = complete_records["brand"].value_counts()

repeated_by_brand = repeated_records["brand"].value_counts()

repeated_percentage = (repeated_by_brand / total_by_brand * 100).round(1)

print(repeated_percentage)

# Step 8.7 - Create a bar chart

percentages = repeated_percentage.sort_values(ascending=False)

colors = ["lightgrey"] * len(percentages)
colors[0] = "#007953"

fig, ax = plt.subplots(figsize=(8, 4))

percentages.plot(kind="bar", ax=ax, color=colors, rot=0)

ax.set_title("Fewer than 5% of complete records have repeated negative results")
ax.set_xlabel("Supermarket chain")
ax.set_ylabel("Records with repeated negative results (%)")
ax.set_ylim(0, 6)

ax.spines[["top", "right"]].set_visible(False)
ax.bar_label(ax.containers[0])

fig.savefig(visualizations / "rq2_results.png", dpi=200, bbox_inches="tight")

plt.close(fig)

# Step 9.3 - Results after a negative inspection

positive_next = 0
negative_next = 0

for i in [1, 2, 3]:

    older = discount[result_cols[i]]
    newer = discount[result_cols[i - 1]]

    negative_before = older.isin([2, 3, 4])

    positive_next = positive_next + (negative_before & (newer == 1)).sum()

    negative_next = negative_next + (negative_before & newer.isin([2, 3, 4])).sum()

print("Next inspection without remarks:", positive_next)
print("Next inspection with negative result:", negative_next)

# Step 9.4 - Calculate percentages

total = positive_next + negative_next

positive_percentage = round(positive_next / total * 100, 1)
negative_percentage = round(negative_next / total * 100, 1)

print("Total comparisons:", total)
print("Next inspection without remarks:", positive_percentage, "%")
print("Next inspection with negative result:", negative_percentage, "%")

# Step 9.5 - Create a bar chart

outcomes = pd.Series({
    "Without remarks": positive_percentage,
    "Negative again": negative_percentage
})

fig, ax = plt.subplots(figsize=(8, 4))

outcomes.plot(
    kind="bar",
    ax=ax,
    color=["#007953", "lightgrey"],
    rot=0
)

ax.set_title("Most negative inspections are followed by a result without remarks")
ax.set_xlabel("Next inspection result")
ax.set_ylabel("Inspection comparisons (%)")
ax.set_ylim(0, 100)

ax.spines[["top", "right"]].set_visible(False)
ax.bar_label(ax.containers[0])

fig.savefig(visualizations / "rq3_results.png", dpi=200, bbox_inches="tight")

plt.close(fig)
