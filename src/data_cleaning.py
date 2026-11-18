
import pandas as pd

# Load original dataset
df = pd.read_csv("data/retail_sales.csv")

print("Original dataset shape:", df.shape)

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Check data quality
print("Unique transaction IDs:", df["Transaction ID"].is_unique)
print("Invalid dates:", df["Date"].isna().sum())

# Validate sales amounts
calculated_amount = df["Quantity"] * df["Price per Unit"]
incorrect = (df["Total Amount"] != calculated_amount).sum()
print("Incorrect transaction amounts:", incorrect)

# Check invalid values
print("Invalid quantities:", (df["Quantity"] <= 0).sum())
print("Invalid prices:", (df["Price per Unit"] <= 0).sum())
print("Invalid ages:", ((df["Age"] < 0) | (df["Age"] > 120)).sum())

# Sort records by date
df = df.sort_values("Date")


# Save cleaned dataset
df.to_csv("data/cleaned_retail_sales.csv", index=False)



print("Final dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")
