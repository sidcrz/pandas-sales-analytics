import pandas as pd

customers=pd.read_csv("customers.csv")
orders=pd.read_csv("orders.csv")
rates=pd.read_csv("exchange_rates.csv")

print(customers.head())
print(orders.head())

# --- Data Quality Checks ---

print("\n🔍 Customers Info:")
print(customers.info())

print("\n🔍 Orders Info:")
print(orders.info())

print("\n🔍 Exchange Rates Info:")
print(rates.info())


print("\n✅ Checking for missing values:")
print("Customers missing values:\n", customers.isnull().sum())
print("Orders missing values:\n", orders.isnull().sum())
print("Rates missing values:\n", rates.isnull().sum())
print("\n✅ Checking for duplicates in orders:")
print("Duplicates:", orders.duplicated().sum())

# --- Data Transformation ---

# 1. Drop duplicates (if any)
orders.drop_duplicates(inplace=True)

# 2. Merge all three datasets
sales = orders.merge(customers, on="customer_id", how="left")
sales = sales.merge(rates, on="country", how="left")

# 3. Calculate amount in local currency
sales["amount_local"] = sales["amount"] * sales["usd_rate"]

# 4. Extract order month for trend analysis
sales["order_month"] = pd.to_datetime(sales["date"]).dt.to_period("M")

print("\n✅ Data merged and transformed successfully!")
print(sales.head())



# --- Analytics: Generate Insights ---

# 1. Total revenue per country
revenue_by_country = (
    sales.groupby("country")["amount_local"]
    .sum()
    .reset_index()
    .sort_values(by="amount_local", ascending=False)
)

# 2. Top customers by amount spent
top_customers = (
    sales.groupby("customer_name")["amount_local"]
    .sum()
    .reset_index()
    .sort_values(by="amount_local", ascending=False)
)

# 3. Monthly revenue trend
monthly_sales = (
    sales.groupby("order_month")["amount_local"]
    .sum()
    .reset_index()
    .sort_values(by="order_month")
)

print("\n💰 Revenue by Country:")
print(revenue_by_country)

print("\n👑 Top Customers:")
print(top_customers)

print("\n📈 Monthly Sales Trend:")
print(monthly_sales)



# --- Load (Save Outputs) ---
sales.to_csv("cleaned_sales.csv", index=False)
revenue_by_country.to_csv("revenue_by_country.csv", index=False)
top_customers.to_csv("top_customers.csv", index=False)
monthly_sales.to_csv("monthly_sales.csv", index=False)

print("\n✅ ETL pipeline completed successfully! Clean data and reports saved.")
