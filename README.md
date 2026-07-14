# Sales Exploratory Data Analysis (EDA) Project

This repository contains a complete **Exploratory Data Analysis (EDA)** project on a sales dataset.  
The goal is to analyze sales data, discover patterns and trends, identify correlations, and present useful business insights using Python.

## Project Objective

To perform EDA on sales data and answer questions such as:

- Which product category generates the highest sales and profit?
- Which region performs best?
- How do discounts affect profit?
- Which variables are most correlated with sales and profit?
- What trends can be observed over time?

## Key Features

- Data loading and cleaning
- Missing value and duplicate checks
- Statistical summary
- Sales, profit, region, segment, and category analysis
- Correlation analysis
- Discount impact analysis
- Data visualizations using Matplotlib and Seaborn
- Auto-generated insights
- Output files and charts saved automatically

## Repository Structure

```text
Sales-EDA-Project/
│
├── README.md
├── requirements.txt
├── sales_eda_code.py
├── sales_data.csv
│
└── eda_outputs/
    ├── EDA_OUTPUT_REPORT.html
    ├── EDA_OUTPUT_SUMMARY.md
    ├── cleaned_sales_data.csv
    ├── statistical_summary.csv
    ├── correlation_matrix.csv
    ├── profit_correlations.csv
    ├── sales_correlations.csv
    ├── summary_by_product_category.csv
    ├── summary_by_region.csv
    ├── summary_by_segment.csv
    ├── summary_by_discount_band.csv
    ├── console_output.txt
    ├── 01_monthly_sales_trend.png
    ├── 02_sales_by_category.png
    ├── 03_profit_by_category.png
    ├── 04_sales_by_region.png
    ├── 05_correlation_heatmap.png
    ├── 06_discount_vs_profit.png
    ├── 07_sales_distribution.png
    └── 08_profit_margin_by_category.png
```

## Dataset Columns

The dataset contains sales transaction records with columns such as:

- `Order_ID`
- `Order_Date`
- `Region`
- `Segment`
- `Product_Category`
- `Product_Name`
- `Quantity`
- `Unit_Price`
- `Discount`
- `Sales`
- `Shipping_Cost`
- `Profit`
- `Profit_Margin`
- `Discount_Band`

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## How to Run the Project

### 1. Clone this repository

```bash
git clone https://github.com/your-username/Sales-EDA-Project.git
cd Sales-EDA-Project
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the EDA script

```bash
python sales_eda_code.py
```

The script will:

- Load `sales_data.csv`
- Clean and process the data
- Generate statistical summaries
- Create charts
- Save all outputs in the `eda_outputs/` folder

## Main Output Summary

| Metric | Value |
|---|---:|
| Rows analyzed | 1,000 |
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

## Key Insights

1. **Technology** generated the highest sales and profit.
2. **East region** had the highest sales.
3. **Consumer segment** contributed the largest sales volume.
4. **Discount and profit have a negative correlation of -0.35**, meaning higher discounts generally reduce profit.
5. **Very High discount orders produced negative profit**, showing that excessive discounting can hurt business performance.
6. **Sales has the strongest positive relationship with profit**, with a correlation of **0.85**.

## Visualizations Included

- Monthly Sales Trend
- Sales by Product Category
- Profit by Product Category
- Sales by Region
- Correlation Heatmap
- Discount vs Profit Scatter Plot
- Sales Distribution
- Profit Margin by Product Category

## Final Conclusion

This EDA project shows that sales and profit are strongly influenced by product category, region, customer segment, discount level, and order value. The analysis also shows that high discounts can reduce profit, so discounting strategies should be carefully monitored.

## Author

Created as an EDA learning project for data analysis practice.
