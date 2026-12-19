# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 5
# Question: 5.1

import pandas as pd

# Step 1: Create sales dataset
data = {
    "Product": [
        "Laptop", "Mobile", "Tablet", "Laptop", "Mobile",
        "Tablet", "Laptop", "Mobile", "Tablet", "Laptop",
        "Mobile", "Tablet", "Laptop", "Mobile", "Tablet"
    ],
    "Quantity": [
        2, 3, 1, 2, 4, 2, 3, 2, 1, 5, 3, 2, None, 4, 1
    ],
    "Price": [
        50000, 15000, 20000, 50000, 15000,
        20000, 50000, 15000, 20000, 50000,
        15000, 20000, 50000, 15000, 20000
    ],
    "Region": [
        "North", "South", "East", "North", "South",
        "East", "West", "South", "East", "North",
        "West", "East", "West", "South", "East"
    ]
}

df = pd.DataFrame(data)

# Step 2: Add duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Step 3: Remove duplicate records
df = df.drop_duplicates()

# Step 4: Handle missing values
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

# Step 5: Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Step 6: Filter records using loc
high_sales = df.loc[df["Total_Sales"] >= 50000]

print("\nHigh Sales Records:")
print(high_sales)

# Step 7: Filter records using iloc
print("\nFirst Five Records:")
print(df.iloc[:5])

# Step 8: Group data by product
summary = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Revenue=("Total_Sales", "sum")
)

print("\nProduct-wise Sales Summary:")
print(summary)

# Step 9: Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Step 10: Save cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned dataset saved successfully!")
