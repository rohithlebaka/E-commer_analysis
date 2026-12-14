import numpy as np 
import pandas as pd 

df = pd.read_csv("..\datasets\cleaned_sales.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

#calculating total revenue
total_revenue = df['Total_cost'].sum()
print("total revenue = ",total_revenue)

#top 5 selling products
nof_Units_products = (df.groupby("Product",as_index=False)["Quantity"].sum().sort_values(by='Quantity',ascending=False)).iloc[0:5,0]
print("Top 5 products are :")
print(nof_Units_products.to_list())

#Identifying the highest revenue category
revenue_collected = (df.groupby("Category",as_index=False)["Total_cost"].sum().sort_values(by="Total_cost",ascending=False))
print(f"Heighest revenue Category= {revenue_collected['Category'].iloc[0]}")
print(f"Heighest revenue Collected= {revenue_collected['Total_cost'].iloc[0]}")



##Monthly sales
cat = df.groupby(df['Order_Date'].dt.month_name())['Total_cost'].sum()
print("Montly sales:")
print(cat)

##top customer
customer_totals = df.groupby('Customer_ID',as_index=False)['Total_cost'].sum().sort_values(by="Total_cost",ascending=False)
print(f"Top Customer = {customer_totals['Customer_ID'].iloc[0]}")
print(f"Top Customer_Total = {customer_totals['Total_cost'].iloc[0]}")

##payments methods
df['Payment_Method'].value_counts()
pm = df.groupby('Payment_Method',as_index=False)['Total_cost'].sum().sort_values(by='Total_cost',ascending=False)
print("payment methods :")
print(pm)