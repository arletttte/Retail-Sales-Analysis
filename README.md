# Retail Sales Analysis Usin# Retail Sales Analysis Using Python

## Project Overview

This project explores retail sales data using Python to identify sales trends, understand customer purchasing behavior, and evaluate product category performance.

The analysis uses a dataset containing **1,000 retail transactions and 9 columns**. Through data cleaning, exploratory data analysis (EDA), and data visualization, the project uncovers meaningful patterns and generates business insights.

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
2. Inspect dataset structure and data quality.
3. Analyze total revenue and transaction performance.
4. Identify top-performing product categories.
5. Compare revenue by customer gender.
6. Analyze monthly sales trends.
7. Explore customer demographics and purchasing behavior.
8. Create visualizations to communicate business insights.

## Dataset Description

The dataset contains 1,000 retail transactions and 9 columns with information about customer demographics, product categories, transaction dates, quantities, and sales amounts.

The data was reviewed and validated to ensure consistency before performing the analysis.

### Data Quality Checks

The cleaning process included checking for:

- Missing values
- Duplicate records
- Invalid transaction dates
- Invalid quantities
- Invalid prices
- Invalid customer ages
- Transaction amount consistency

## Key Findings

The analysis produced the following results:

| Metric | Result |
|---|---:|
| Total Revenue | $456,000 |
| Total Transactions | 1,000 |
| Average Transaction Value | $456 |
| Highest Revenue Category | Electronics ($156,905) |
| Highest Revenue Month | May 2023 ($53,150) |
| Highest Revenue Age Group | 51–60 ($100,085) |
| Highest Quantity Sold | Clothing (894 units) |
| Female Customer Revenue | $232,840 |
| Male Customer Revenue | $223,160 |

## Exploratory Data Analysis

The project examines several aspects of retail performance:

- Revenue by product category
- Revenue by customer gender
- Revenue by customer age group
- Customer distribution by age group
- Quantity sold by product category
- Monthly revenue and transaction trends

## Data Visualizations

The analysis includes charts created with Matplotlib and Seaborn to communicate patterns and trends.

Visualizations include:

- Category sales
- Gender sales
- Monthly sales
- Age group sales
- Category quantity sold

## Business Recommendations

Based on the analysis, the following recommendations were identified:

1. **Inventory Management:** Maintain appropriate inventory levels for Electronics and Clothing due to their strong sales performance.
2. **Category Growth:** Explore marketing strategies and product opportunities to increase Beauty category sales.
3. **Seasonal Performance:** Investigate the factors contributing to May 2023's high sales performance.
4. **Customer Segmentation:** Develop targeted marketing strategies based on customer age groups and purchasing behavior.
5. **Data Investigation:** Examine the unusually low January 2024 transaction count before drawing conclusions about monthly sales performance.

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
│   ├── data_inspection.py
│   ├── data_cleaning.py
│   └── eda_analysis.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: This structure represents the intended organization. Adjust it to match the actual files and folders in the repository.*

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/arletttte/retail-sales-analysis.git
```

### 2. Navigate to the project directory

```bash
cd retail-sales-analysis
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the analysis scripts

```bash
python src/data_inspection.py
```

```bash
python src/data_cleaning.py
```

```bash
python src/eda_analysis.py
```

## What I Learned

Through this project, I gained practical experience in:

- Cleaning and validating datasets using Python.
- Manipulating data with Pandas and NumPy.
- Performing exploratory data analysis (EDA).
- Identifying sales trends and customer purchasing patterns.
- Creating visualizations using Matplotlib and Seaborn.
- Translating analytical findings into business recommendations.
- Managing projects using Git and GitHub.

## Conclusion

This project demonstrates the application of Python in data cleaning, exploratory data analysis, and data visualization.

By examining retail transactions, customer demographics, and product performance, the analysis provides insights into revenue trends and purchasing behavior that can support data-driven business decisions.
## Author

Arlette 

Beginner Data Analyst | Learning Python, Data Analysis, and Data Visualization
