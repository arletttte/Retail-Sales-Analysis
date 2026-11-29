import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. SETUP
# ==========================================

os.makedirs("outputs", exist_ok=True)

sns.set_theme(style="whitegrid")

df = pd.read_csv("outputs/cleaned_retail_sales.csv")

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

print("\n================================")
print("     RETAIL SALES ANALYSIS")
print("================================")

# ==========================================
# 2. DATASET INFORMATION
# ==========================================

print("\n--- DATASET INFORMATION ---")

print("Dataset Shape:", df.shape)
print("Total Customers:", df["Customer ID"].nunique())
print("Total Transactions:", df["Transaction ID"].nunique())
print("First Transaction:", df["Date"].min())
print("Last Transaction:", df["Date"].max())

print("\nMissing Values:")
print(df.isnull().sum())

# ==========================================
# 3. SALES SUMMARY
# ==========================================

print("\n--- SALES SUMMARY ---")

total_revenue = df["Total Amount"].sum()
total_transactions = df["Transaction ID"].nunique()
average_transaction = df["Total Amount"].mean()

print("Total Revenue:", total_revenue)
print("Total Transactions:", total_transactions)
print("Average Transaction Value:", round(average_transaction, 2))

# ==========================================
# 4. REVENUE BY PRODUCT CATEGORY
# ==========================================

print("\n--- REVENUE BY PRODUCT CATEGORY ---")

category_sales = df.groupby("Product Category")["Total Amount"].sum()

print(category_sales.sort_values(ascending=False))

plt.figure(figsize=(10, 6))

category_sales.sort_values().plot(kind="bar")

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.tight_layout()

plt.savefig("outputs/category_sales.png")
plt.close()

# ==========================================
# 5. REVENUE BY GENDER
# ==========================================

print("\n--- REVENUE BY GENDER ---")

gender_sales = df.groupby("Gender")["Total Amount"].sum()

print(gender_sales)

plt.figure(figsize=(8, 6))

gender_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("Revenue by Gender")
plt.ylabel("")
plt.tight_layout()

plt.savefig("outputs/gender_sales.png")
plt.close()

# ==========================================
# 6. MONTHLY SALES
# ==========================================

print("\n--- MONTHLY SALES ---")

df["Month"] = df["Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total Amount"].sum()

print(monthly_sales)

plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Retail Sales Trends")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/monthly_sales.png")
plt.close()

# ==========================================
# 7. MONTHLY TRANSACTION COUNTS
# ==========================================

print("\n--- MONTHLY TRANSACTION COUNTS ---")

monthly_transactions = df.groupby("Month")["Transaction ID"].count()

print(monthly_transactions)

monthly_transactions.to_csv(
    "outputs/monthly_transactions.csv"
)

# ==========================================
# 8. CUSTOMER AGE ANALYSIS
# ==========================================

print("\n--- CUSTOMER AGE ANALYSIS ---")

df["Age Group"] = pd.cut(
    df["Age"],
    bins=[0, 20, 30, 40, 50, 60, 100],
    labels=[
        "Under 20",
        "20-30",
        "31-40",
        "41-50",
        "51-60",
        "Above 60"
    ],
    include_lowest=True
)

age_sales = df.groupby(
    "Age Group",
    observed=False
)["Total Amount"].sum()

age_customers = df.groupby(
    "Age Group",
    observed=False
)["Customer ID"].nunique()

print("\nRevenue by Age Group:")
print(age_sales.sort_values(ascending=False))

print("\nCustomers by Age Group:")
print(age_customers)

plt.figure(figsize=(10, 6))

age_sales.plot(kind="bar")

plt.title("Revenue by Customer Age Group")
plt.xlabel("Age Group")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/age_group_sales.png")
plt.close()

# ==========================================
# 9. QUANTITY SOLD BY CATEGORY
# ==========================================

print("\n--- QUANTITY SOLD BY CATEGORY ---")

category_quantity = df.groupby(
    "Product Category"
)["Quantity"].sum()

print(category_quantity.sort_values(ascending=False))

plt.figure(figsize=(10, 6))

category_quantity.sort_values().plot(kind="bar")

plt.title("Quantity Sold by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Quantity Sold")
plt.tight_layout()

plt.savefig("outputs/category_quantity.png")
plt.close()

# ==========================================
# 10. BEST SALES MONTH
# ==========================================

print("\n--- BEST SALES MONTH ---")

best_month = monthly_sales.idxmax()
best_revenue = monthly_sales.max()

print("Best Sales Month:", best_month)
print("Best Month Revenue:", best_revenue)

# ==========================================
# 11. SAVE REPORTS
# ==========================================

category_sales.to_csv("outputs/category_revenue.csv")
gender_sales.to_csv("outputs/gender_revenue.csv")
monthly_sales.to_csv("outputs/monthly_revenue.csv")
age_sales.to_csv("outputs/age_group_revenue.csv")
age_customers.to_csv("outputs/age_group_customers.csv")
category_quantity.to_csv("outputs/category_quantity.csv")

# ==========================================
# 12. FINAL SUMMARY
# ==========================================

print("\n================================")
print("   EDA COMPLETED SUCCESSFULLY")
print("================================")

print("Total Revenue:", total_revenue)
print("Total Transactions:", total_transactions)
print("Average Transaction Value:", round(average_transaction, 2))

print("\nAll charts and reports saved in outputs/")

print("\nThank you for running Retail Sales Analysis!")


#