"""Births in Ireland by age of mother, 2008-2024 (CSO PxStat VSA15). Where did the fall in births come from?
Independent learning exercise on public data. Run: python births_mother_age.py (pandas, matplotlib, theme.py)."""
import os, urllib.request, pandas as pd, theme as T
API = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/%s/CSV/1.0/en"
if not os.path.exists("VSA15.csv"): urllib.request.urlretrieve(API % "VSA15", "VSA15.csv")
d = pd.read_csv("VSA15.csv", encoding="utf-8-sig")
ages = ['Under 20 years', '20 - 24 years', '25 - 29 years', '30 - 34 years', '35 - 39 years', '40 - 44 years', '45 years and over', 'Age not stated']
# Check 1: for every year and region the age groups add up to the "All ages" row
a = d[d["Age Group of Mother"].isin(ages)].groupby(["Year", "Region"]).VALUE.sum()
b = d[d["Age Group of Mother"] == "All ages"].set_index(["Year", "Region"]).VALUE
assert (a - b).abs().max() == 0, "age groups do not add up"
# All regions (including 'Outside the State') = all births in the table
n = d[d["Age Group of Mother"].isin(ages)].groupby(["Year", "Age Group of Mother"]).VALUE.sum().unstack()[ages]
n["all"] = n.sum(axis=1)
n["u35"] = n[ages[:4]].sum(axis=1); n["o35"] = n[ages[4:7]].sum(axis=1)
n["share35"] = (100 * n.o35 / n["all"]).round(1)
n[["all", "u35", "o35", "share35"]].to_csv("births_mother_age.csv"); print(n[["all", "u35", "o35", "share35"]].iloc[[0, 5, 11, 16]])
# Check 2: 2008-2012 totals against VSA01 births (both sexes) from the same CSO source
if not os.path.exists("VSA01.csv"): urllib.request.urlretrieve(API % "VSA01", "VSA01.csv")
v = pd.read_csv("VSA01.csv", encoding="utf-8-sig"); v = v[v.Sex == "Both sexes"].set_index("Year").VALUE
print("VSA15 total minus VSA01:", (n["all"] - v.reindex(n.index)).dropna().astype(int).to_dict())
fall = n["all"].iloc[0] - n["all"].iloc[-1]; fall_u35 = n.u35.iloc[0] - n.u35.iloc[-1]
print(f"fall {int(fall)}, of which mothers under 35: {int(fall_u35)} ({100*fall_u35/fall:.0f}%); mothers 35+ change {int(n.o35.iloc[-1]-n.o35.iloc[0])}")
f = T.fig(); T.header(f, "Project 15  |  CSO births by age of mother, 2008-2024", "The fall in births is all in mothers under 35")
ax = f.add_axes([.07, .14, .55, .62])
ax.plot(n.index, n.u35, color=T.ACC, lw=4); ax.plot(n.index, n.o35, color=T.HI, lw=4)
ax.text(2008.3, n.u35.iloc[0] + 1800, f"Under 35  {n.u35.iloc[0]:,.0f}", color=T.ACC, fontsize=14, fontweight="bold"); ax.text(2024, n.u35.iloc[-1] - 4500, f"{n.u35.iloc[-1]:,.0f}", color=T.ACC, fontsize=14, fontweight="bold", ha="right")
ax.text(2008.3, n.o35.iloc[0] + 3200, f"35 and over  {n.o35.iloc[0]:,.0f}", color=T.HI, fontsize=14, fontweight="bold"); ax.text(2024, n.o35.iloc[-1] + 3200, f"{n.o35.iloc[-1]:,.0f}", color=T.HI, fontsize=14, fontweight="bold", ha="right")
ax.set_ylim(0, 62000); ax.set_xticks([2008, 2012, 2016, 2020, 2024]); ax.set_yticks([0, 20000, 40000, 60000]); ax.set_yticklabels(["0", "20k", "40k", "60k"]); ax.grid(axis="x", visible=False)
ax.set_title("Births per year, by age of mother", color=T.TXT, fontsize=14, loc="left")
T.big(f, .68, .80, f"{n.share35.iloc[0]:.0f}% to {n.share35.iloc[-1]:.0f}%", "of births are to mothers\naged 35 and over, 2008 to 2024", T.HI, w=24)
T.big(f, .68, .46, f"-{int(fall_u35):,}", f"births a year to mothers under 35.\nMothers 35+: {int(n.o35.iloc[-1]-n.o35.iloc[0]):+,}", T.ACC, w=26)
T.footer(f, "Source: CSO table VSA15 (births by region and age of mother), all regions summed.")
f.savefig("births_mother_age_chart.png", dpi=150); f.savefig("/downloads/theme/p15_post.png")
