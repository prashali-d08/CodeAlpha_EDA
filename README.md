# Task 2: Exploratory Data Analysis (EDA) — Retail Sales

## Overview
This project performs Exploratory Data Analysis (EDA) on a retail sales dataset (`retail_sales_dataset[1].csv`) containing **1,000 transactions** and **9 columns** (`Transaction ID`, `Date`, `Customer ID`, `Gender`, `Age`, `Product Category`, `Quantity`, `Price per Unit`, and `Total Amount`) covering dates from `2023-01-01` to `2024-01-01`.

## Analytical Questions
1. **Overall Performance:** What are the total sales and average/median order values across the dataset?
2. **Category Comparison:** Which product category (`Electronics`, `Clothing`, or `Beauty`) generates the highest total revenue?
3. **Monthly Trends:** Which months saw peak sales versus slower sales?
4. **Customer Segments:** How does order value and spending vary across gender and age groups?
5. **Data Quality:** Are there missing values, duplicate rows, calculation mismatches, or edge cases in the dataset?

## Key Findings
- **Total & Average Sales:** Total revenue across all 1,000 orders is **$456,000**, with an average order value of **$456.00** and a median order value of **$135.00** (indicating higher-priced items pull the mean above the median).
- **Product Category Performance:** Revenue is fairly balanced across categories, with **Electronics** leading slightly at **$156,905**, followed closely by **Clothing** at **$155,580** and **Beauty** at **$143,515**.
- **Monthly Trend:** Among full months, **May 2023 (`2023-05`)** had the highest sales at **$53,150**, while **September 2023 (`2023-09`)** had the lowest sales at **$23,620**. January 2024 (`2024-01`) shows only **$1,530** across **2 orders** because the dataset ends at the start of the year.
- **Data Quality Checks:** Confirmed **0 missing values**, **0 duplicate rows**, and **0 arithmetic mismatches** (`Total Amount == Quantity * Price per Unit`). The `Date` column is stored as text (`object`) and should be parsed with `pd.to_datetime()` for time-series analysis.

## Visual Summary
![Retail Sales EDA Overview](sales_eda_overview.png)

## Repository Files
- `eda_analysis.py` — Python script performing data checks, summary metrics, group aggregations, and chart generation.
- `retail_sales_dataset[1].csv` — Input retail sales dataset.
- `sales_eda_overview.png` — Visual summary of category revenue and monthly sales trends.
- `README.md` — Project documentation and summary of findings.

## How to Run
```bash
python -m pip install pandas matplotlib seaborn
python eda_analysis.py# CodeAlpha_EDA
