"""Superstore retail sales analysis: cleaning (pandas) + SQL (SQLite) + charts + insights.

Run:  python analysis.py
Input:  data/superstore_raw.csv   (Sample Superstore dataset, see README for source)
Output: outputs/  (charts, query results, insights.md)  and  powerbi/superstore_clean.csv
"""
import re
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

OUT, PBI = Path("outputs"), Path("powerbi")
OUT.mkdir(exist_ok=True); PBI.mkdir(exist_ok=True)

# ---------- 1. Load & clean ----------
raw = pd.read_csv("data/superstore_raw.csv", encoding="latin1")
print(f"Raw rows: {len(raw):,}")

df = raw.copy()
blank = df["Sales"].isna() | df["Order Date"].isna()           # empty placeholder rows
df = df[~blank]
n_dups = df.duplicated().sum()
df = df.drop_duplicates()                                       # exact duplicate rows
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%m/%d/%Y")
df = df.rename(columns=lambda c: c.strip().lower().replace(" ", "_").replace("-", "_"))
df["row_id"] = df["row_id"].astype(int)
df["profit_margin_pct"] = (100 * df["profit"] / df["sales"]).round(2)
df["ship_days"] = (df["ship_date"] - df["order_date"]).dt.days
print(f"Removed {blank.sum():,} blank rows and {n_dups:,} duplicate rows -> {len(df):,} clean rows")
assert df["sales"].gt(0).all() and df["discount"].between(0, 1).all()

df.to_csv(PBI / "superstore_clean.csv", index=False)           # ready for Power BI / Excel

# ---------- 2. SQL layer ----------
con = sqlite3.connect(":memory:")
df.assign(order_date=df["order_date"].dt.strftime("%Y-%m-%d"),
          ship_date=df["ship_date"].dt.strftime("%Y-%m-%d")).to_sql("orders", con, index=False)
queries = {}
for block in re.split(r"-- name: ", Path("sql/queries.sql").read_text())[1:]:
    name, body = block.split("\n", 1)
    queries[name.strip()] = pd.read_sql_query(body.strip().rstrip(";"), con)
    queries[name.strip()].to_csv(OUT / f"{name.strip()}.csv", index=False)

# ---------- 3. Charts ----------
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 110})
BLUE, GREY, RED = "#2f6db5", "#9aa5b1", "#c0392b"

m = queries["monthly_revenue"]
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(m["month"], m["revenue"], color=BLUE, marker="o", ms=3)
ax.set_title("Monthly revenue (2015-2018)"); ax.set_ylabel("Revenue ($)")
ax.set_xticks(range(0, len(m), 4)); ax.set_xticklabels(m["month"][::4], rotation=45)
fig.tight_layout(); fig.savefig(OUT / "monthly_revenue.png"); plt.close(fig)

c = queries["category_performance"]
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(c["category"], c["margin_pct"], color=BLUE)
ax.set_title("Profit margin by category (%)")
for i, v in enumerate(c["margin_pct"]):
    ax.text(i, v + 0.3, f"{v}%", ha="center")
fig.tight_layout(); fig.savefig(OUT / "category_margin.png"); plt.close(fig)

s = queries["subcategory_profit"]
fig, ax = plt.subplots(figsize=(7, 5))
ax.barh(s["sub_category"], s["profit"], color=[RED if v < 0 else BLUE for v in s["profit"]])
ax.axvline(0, color=GREY, lw=1); ax.set_title("Profit by sub-category ($)")
fig.tight_layout(); fig.savefig(OUT / "subcategory_profit.png"); plt.close(fig)

d = queries["discount_impact"]
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(d["discount"].map(lambda x: f"{x:.0%}"), d["margin_pct"],
       color=[BLUE if v >= 0 else RED for v in d["margin_pct"]])
ax.axhline(0, color=GREY, lw=1)
ax.set_title("Profit margin by discount level (%)"); ax.set_xlabel("Discount")
fig.tight_layout(); fig.savefig(OUT / "discount_vs_margin.png"); plt.close(fig)

# ---------- 4. Insights ----------
total_rev, total_profit = df["sales"].sum(), df["profit"].sum()
reg = queries["region_performance"]
yr = queries["yearly_summary"]
loss_subs = s[s["profit"] < 0]
neg = d[d["margin_pct"] < 0]
q4 = df[df["order_date"].dt.month.isin([11, 12])]["sales"].sum() / total_rev * 100
cat_low = c.sort_values("margin_pct").iloc[0]
lines = [
    "# Key insights",
    f"- Total revenue ${total_rev:,.0f}; profit ${total_profit:,.0f} ({100 * total_profit / total_rev:.1f}% margin).",
    f"- Revenue grew from ${yr['revenue'].iloc[0]:,.0f} (2015) to ${yr['revenue'].iloc[-1]:,.0f} (2018).",
    f"- Nov-Dec account for {q4:.1f}% of revenue (strong seasonality).",
    f"- Top region by revenue: {reg.iloc[0]['region']}; lowest margin region: "
    f"{reg.sort_values('margin_pct').iloc[0]['region']} ({reg['margin_pct'].min()}%).",
    f"- {cat_low['category']} has the weakest margin ({cat_low['margin_pct']}%); loss-making sub-categories: "
    f"{', '.join(loss_subs['sub_category'])}.",
    f"- Discounts of {neg['discount'].min():.0%} or more turn margin negative "
    f"(orders at {neg['discount'].min():.0%} discount: {neg.iloc[0]['margin_pct']}% margin).",
]
(OUT / "insights.md").write_text("\n".join(lines))
print("\n".join(lines))
