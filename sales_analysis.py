import pandas as pd
df = pd.read_excel("Task1_Sales_Cleaned_200_Rows.xlsx")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("Rows:", len(df))
print("Missing values:")
print(df.isna().sum())
print("Duplicate Order IDs:", df["Order_ID"].duplicated().sum())

print("Total Sales:", df["Sales_INR"].sum())
print("Total Orders:", df["Order_ID"].nunique())
print("Total Quantity:", df["Quantity"].sum())
print("Average Order Value:", df["Sales_INR"].sum()/df["Order_ID"].nunique())

print("\nSales by Region:")
print(df.groupby("Region")["Sales_INR"].sum().sort_values(ascending=False))

print("\nSales by Category:")
print(df.groupby("Product_Category")["Sales_INR"].sum().sort_values(ascending=False))

print("\nTop 10 Products:")
print(df.groupby("Product_Name")["Sales_INR"].sum().sort_values(ascending=False).head(10))
