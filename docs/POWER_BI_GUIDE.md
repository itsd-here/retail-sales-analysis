# Build the Power BI dashboard (about 45 minutes)

Power BI Desktop is free (Windows). Use `powerbi/superstore_clean.csv`.

## 1. Load data
Home -> Get data -> Text/CSV -> `superstore_clean.csv` -> **Transform data**.
Check types: `order_date`, `ship_date` = Date; `sales`, `profit`, `discount`, `profit_margin_pct` = Decimal;
`quantity` = Whole number. Close & Apply.

## 2. Create measures (Modeling -> New measure)
```DAX
Total Sales   = SUM(orders[sales])
Total Profit  = SUM(orders[profit])
Profit Margin % = DIVIDE([Total Profit], [Total Sales])
Orders        = DISTINCTCOUNT(orders[order_id])
Customers     = DISTINCTCOUNT(orders[customer_id])
Sales LY      = CALCULATE([Total Sales], SAMEPERIODLASTYEAR(orders[order_date]))
YoY Growth %  = DIVIDE([Total Sales] - [Sales LY], [Sales LY])
```
(The table is named after the CSV file; adjust `orders[...]` to your table name. Add a Date table
if SAMEPERIODLASTYEAR complains: `Calendar = CALENDARAUTO()` and relate it to `order_date`.)

## 3. Page layout
| Visual | Fields |
|---|---|
| 4 KPI cards | Total Sales, Total Profit, Profit Margin %, Orders |
| Line chart | Axis: order_date (Month); Values: Total Sales, Total Profit |
| Clustered bar | Axis: category; Values: Profit Margin % |
| Bar chart | Axis: sub_category; Values: Total Profit (turn negatives red) |
| Map or bar | Location: state; Values: Total Sales |
| Column chart | Axis: discount; Values: Profit Margin % (shows losses above 30%) |
| Slicers | year, region, segment |

## 4. Finish
- Title the page "Superstore Sales Performance"; keep one colour palette; add a text box with 3 insights
  from `outputs/insights.md`.
- File -> Export -> PDF, take a screenshot, save it as `docs/dashboard.png`, and uncomment the image line in README.md.
- Save the `.pbix` file in the repo (or on Google Drive and link it).
