import pandas as pd
import matplotlib.pyplot as plt

file_1='Employee_data_project/sales_data.csv'
file_2='Employee_data_project/customer_churn.csv'

sales_df=pd.read_csv(file_1)
churn_df=pd.read_csv(file_2)

# cleaning and creating report using function
def clean_and_report(df,name):
    print(f"\n--- DATA TYPES IN {name} ---")
    print(f"Shape: {df.shape}") 
    print(f"Columns: {df.columns.tolist()}")
    print(f"Data Types:\n{df.dtypes}")

    missing = df.isnull().sum().sum()
    dupes = df.duplicated().sum()

    df_cleaned = df.fillna(0).drop_duplicates()

    print('---------------------------------------------')
    print(f"------- CLEANING DETAILS OF {name} ------")
    print(f"Missing values: {missing}")
    print(f"Duplicates removed: {dupes}")
    print('---------------------------------------------')
    
    return df_cleaned

#calling the function
sales_df = clean_and_report(sales_df, "SALES DATA")
churn_df = clean_and_report(churn_df, "CHURN DATA")

# 2. Final Cleaning: Convert Date columns to proper format
sales_df['Date'] = pd.to_datetime(sales_df['Date'])


# Simple sum of sales per customer
top_customers = sales_df.groupby('Customer_ID')['Total_Sales'].sum()

# Sort to see the winners
print(top_customers.sort_values(ascending=False).head(5))

# Analysing regional distribution
# Group by Region and sum the money
regional_sales = sales_df.groupby('Region')['Total_Sales'].sum()

# Print the ranking
print(regional_sales.sort_values(ascending=False))

# Merging to calculate lifetime value
# Step A: Make the column names identical (The ID given in both files are different)
churn_df_renamed = churn_df.rename(columns={'CustomerID': 'Customer_ID'})

# We make sure both files use the same ID format
sales_df['Customer_ID'] = sales_df['Customer_ID'].str.replace('CUST', 'C')

# Step B: Merge
final_df = pd.merge(sales_df, churn_df_renamed, on='Customer_ID')

# calculating clv
final_df['CLV'] = final_df['Total_Sales'] + final_df['TotalCharges']
print(final_df[['Customer_ID', 'CLV']].head())

# Create a pivot table showing Total Sales by Region and Product
pivot_table = sales_df.pivot_table(
    values='Total_Sales', 
    index='Product', 
    columns='Region', 
    aggfunc='sum'
)

print("--- Sales Pivot Table ---")
print(pivot_table)

# ---  RETENTION CALCULATION ---
# 1. Count total rows
total_customers = len(churn_df)

# 2. Count rows where Churn is 1 (the number, not text)
# We use .astype(int) just in case they are stored as strings '1'
churned_customers = (churn_df['Churn'].astype(int) == 1).sum()

# 3. Calculate Rate
if total_customers > 0:
    retention_rate = ((total_customers - churned_customers) / total_customers) * 100
else:
    retention_rate = 0

print(f"Total Customers: {total_customers}")
print(f"Churned Customers (Value 1): {churned_customers}")
print(f"Retention Rate: {retention_rate:.2f}%")


# See what products each customer has purchased
customer_products = sales_df.groupby('Customer_ID')['Product'].unique()

# Example: Find customers who bought 'Laptop' but NOT 'Monitor'
laptops_no_monitors = []

for customer, products in customer_products.items():
    if 'Laptop' in products and 'Monitor' not in products:
        laptops_no_monitors.append(customer)

print(f"Found {len(laptops_no_monitors)} customers for Monitor cross-selling!")

# VISUALIZATION

# 1. Bar Chart: Product Performance
sales_df.groupby('Product')['Total_Sales'].sum().sort_values().plot(kind='bar', color='skyblue')
plt.title('Revenue by Product')
plt.show()

# 2. Bar Chart: Regional Performance
sales_df.groupby('Region')['Total_Sales'].sum().sort_values().plot(kind='bar', color='salmon')
plt.title('Revenue by Region')
plt.show()

# 3. Line Chart: Sales Trend
sales_df.groupby('Date')['Total_Sales'].sum().sort_index().plot(kind='line', marker='o')
plt.title('Daily Sales Trend')
plt.show()

# 4. Pie Chart: Retention
churn_df['Churn'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['lightgreen', 'tomato'])
plt.title('Customer Retention Rate')
plt.show()

