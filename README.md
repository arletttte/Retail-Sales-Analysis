# Retail Sales Analysis Using Python

## Project Overview

This project analyzes retail sales data using Python to identify sales trends, customer purchasing behavior, and product category performance.

The analysis uses a dataset containing 1,000 transactions and 9 columns.

## Tools and Technologies

- Python 3.13
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code
- Git and GitHub

## Project Objectives

1. Clean and validate retail sales data.
2. Inspect dataset structure and quality.
3. Analyze overall revenue and transactions.
4. Identify top-performing product categories.
5. Compare revenue by gender.
6. Analyze monthly sales trends.
7. Understand customer demographics.
8. Create visualizations to communicate business insights.

## Key Findings

- Total Revenue: $456,000
- Total Transactions: 1,000
- Average Transaction Value: $456
- Highest Revenue Category: Electronics ($156,905)
- Highest Revenue Month: May 2023 ($53,150)
- Highest Revenue Customer Age Group: 51–60 ($100,085)
- Highest Quantity Sold: Clothing (894 units)
- Female Customer Revenue: $232,840
- Male Customer Revenue: $223,160

## Data Quality

The dataset contains 1,000 records and 9 columns.

The cleaning process checked:
- Missing values
- Duplicate records
- Invalid dates
- Invalid quantities
- Invalid prices
- Invalid ages
- Transaction amount consistency

## Project Structure

```text
retail_sales_analysis/
│
├── data/
│   └── retail_sales.csv
│
├── notebooks/
│
├── outputs/
│   ├── category_sales.png
│   ├── gender_sales.png
│   ├── monthly_sales.png
│   ├── age_group_sales.png
│   └── category_quantity.png
│
├── src/
│   ├── data_cleaning.py
│   ├── data_inspection.py
│   └── eda_analysis.py
│
├── requirements.txt
└── README.md
```

## Business Recommendations

1. Maintain strong inventory levels for Electronics and Clothing.
2. Explore opportunities to increase Beauty category sales.
3. Investigate the factors behind May 2023's strong sales.
4. Develop marketing strategies for different customer age groups.
5. Investigate the unusually low January 2024 transaction count before comparing monthly performance.

## Conclusion

This project demonstrates the use of Python for data cleaning, exploratory data analysis, business insight generation, and data visualization.

The findings provide useful insights into retail revenue, product performance, and customer purchasing behavior.