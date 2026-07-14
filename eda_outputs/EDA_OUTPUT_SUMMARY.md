# Sales EDA Output Summary

## KPI Output

| Metric | Value |
| --- | --- |
| Rows analyzed | 1,000 |
| Columns | 18 |
| Total Sales | ₹103,546,149.80 |
| Total Profit | ₹10,505,659.02 |
| Average Sales per Order | ₹103,546.15 |
| Average Profit per Order | ₹10,505.66 |
| Total Quantity Sold | 4,034 |
| Average Discount | 9.20% |
| Average Profit Margin | 13.15% |
| Best Sales Category | Technology |
| Best Profit Category | Technology |
| Best Sales Region | East |

## Product Category Summary

| Product_Category | Orders | Total_Sales | Total_Profit | Avg_Sales | Avg_Profit |
| --- | --- | --- | --- | --- | --- |
| Technology | 410 | ₹76,834,870.75 | ₹8,697,659.71 | ₹187,402.12 | ₹21,213.80 |
| Furniture | 288 | ₹24,060,568.80 | ₹1,160,535.62 | ₹83,543.64 | ₹4,029.64 |
| Office Supplies | 302 | ₹2,650,710.25 | ₹647,463.69 | ₹8,777.19 | ₹2,143.92 |

## Region Summary

| Region | Orders | Total_Sales | Total_Profit | Avg_Sales | Avg_Profit |
| --- | --- | --- | --- | --- | --- |
| East | 263 | ₹28,198,297.95 | ₹2,802,352.24 | ₹107,217.86 | ₹10,655.33 |
| North | 254 | ₹26,559,611.45 | ₹2,893,629.20 | ₹104,565.40 | ₹11,392.24 |
| West | 238 | ₹24,799,657.60 | ₹2,356,922.51 | ₹104,200.24 | ₹9,903.04 |
| South | 245 | ₹23,988,582.80 | ₹2,452,755.07 | ₹97,912.58 | ₹10,011.25 |

## Key Insights

- Technology is the strongest category for both sales and profit, with total sales of ₹76,834,870.75.
- East is the top region by sales, generating ₹28,198,297.95.
- Consumer is the largest segment by total sales, generating ₹56,335,743.70.
- Discount has a negative correlation with profit (-0.350), meaning higher discounts generally reduce profit in this dataset.
- Very High discount orders are unprofitable overall, showing negative total profit.
- Sales has the strongest positive relationship with profit among numeric variables.

## Generated Charts
- `01_monthly_sales_trend.png` — Monthly Sales Trend
- `02_sales_by_category.png` — Sales by Product Category
- `03_profit_by_category.png` — Profit by Product Category
- `04_sales_by_region.png` — Sales by Region
- `05_correlation_heatmap.png` — Correlation Heatmap
- `06_discount_vs_profit.png` — Discount vs Profit
- `07_sales_distribution.png` — Sales Distribution
- `08_profit_margin_by_category.png` — Profit Margin by Product Category