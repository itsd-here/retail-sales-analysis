# Retail Sales Analysis (Superstore): SQL, Python & Power BI

End-to-end analysis of a real retail dataset: data cleaning, SQL aggregation, visualisation, business
recommendations and a Power BI dashboard.

## Business questions
1. How do revenue and profit trend over time? Is there seasonality?
2. Which categories, sub-categories and regions drive (or lose) profit?
3. Do discounts help or hurt profitability?

## Dataset
Sample Superstore (US retail orders, Jan 2015 - Dec 2018): **9,994 order lines, 793 customers, 5,009 orders**.
The raw file in `data/superstore_raw.csv` came with 806 empty rows, which the cleaning step removes.
It is a public sample dataset widely used for BI practice (originally published by Tableau).

## Tech stack
Python (Pandas, Matplotlib), SQL (SQLite), Power BI.

## Project structure
```
data/superstore_raw.csv     # raw dataset (10,800 rows incl. 806 blank rows)
sql/queries.sql             # 7 analysis queries (GROUP BY, aggregates, ranking)
analysis.py                 # clean -> SQL -> charts -> insights -> Power BI export
outputs/                    # charts, query results, insights.md
powerbi/superstore_clean.csv  # cleaned data for Power BI / Excel
docs/POWER_BI_GUIDE.md      # how to build the dashboard
```

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```

## Key findings
- Total revenue **$2.30M**, profit **$286K** (12.5% margin); revenue grew from $484K (2015) to $733K (2018).
- Nov-Dec generate **29.5%** of annual revenue: plan inventory and campaigns around it.
- **Discounts of 30% or more turn profit negative** (30% discount: -10% margin; 50%: -35%). Cap discounts below 30%.
- **Furniture** has only a 2.5% margin; **Tables, Bookcases and Supplies** lose money. Review pricing and discounting.
- West leads on revenue; Central has the lowest margin (7.9%).

![Monthly revenue](outputs/monthly_revenue.png)
![Discount vs margin](outputs/discount_vs_margin.png)
![Profit by sub-category](outputs/subcategory_profit.png)

## Dashboard
See `docs/POWER_BI_GUIDE.md`. Add your dashboard screenshot as `docs/dashboard.png` and it will show here:

<!-- ![Power BI dashboard](docs/dashboard.png) -->

## Next steps
Sales forecasting (ARIMA/Prophet), customer lifetime value, discount-optimisation simulation.
