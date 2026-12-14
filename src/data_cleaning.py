import numpy as np 
import pandas as pd
df = pd.read_csv(r"C:\Users\rohit\Downloads\hackathon\Ecommerce-Sales-Analysis\datasets\ecommerce_sales_orders.csv")
df["Total_cost"] = df['Quantity']*df['Unit_Price']
##filling nan in city with highest repeated value
df["City"] = df["City"].fillna(df["City"].mode()[0])
##filling nan in Payment_method with highest repeated value
df["Payment_Method"] = df["Payment_Method"].fillna(df["Payment_Method"].mode()[0])
#filling watter bottle price
df["Unit_Price"] = df["Unit_Price"].fillna(399.0)
#changeing electornics to Electronics
df["Category"] = df["Category"].replace('electronics','Electronics')
#handilind blunder value
df = df[df["Quantity"]>0]
#handling date case
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df = df.dropna(subset=["Order_Date"])
#converting to csv
df.to_csv("cleaned_sales.csv", index=False)