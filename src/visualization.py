import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

csv_path = Path(__file__).resolve().parents[1] / "datasets" / "cleaned_sales.csv"
df = pd.read_csv(csv_path)

##1.monthly sales trend
df['Order_Date'] = pd.to_datetime(df['Order_Date'], errors='coerce')

cat = df.groupby(df['Order_Date'].dt.month_name())['Total_cost'].sum()

cat = cat.reindex(
    ["January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"]
).dropna()
print(cat)
plt.bar(cat.index, cat.values)
plt.title("Monthly sales trend",fontsize='23',
                                family='Arial',
                                fontweight='bold',
                                c='Green')
plt.xticks(cat.index)
plt.show()

##2.Category-wise revenue chart

# revenue_collected = df.groupby("Category",as_index=False)["Total_cost"].sum()
# revenue_collected['Total_cost']
# plt.pie(revenue_collected['Total_cost'],labels=revenue_collected['Category'],
#                                         autopct="%.f")

# plt.title("Category wise revenue",c='green' ,fontsize=16, fontweight='bold')
# plt.show()

# ##3.top 10 products
# nof_units_products = (df.groupby("Product",as_index=False)["Quantity"].sum().sort_values(by='Quantity',ascending=False)).iloc[0:10]
# plt.bar(nof_units_products['Product'],nof_units_products['Quantity'])
# plt.title("Top 10 Products:",c='green' ,fontsize=16, fontweight='bold')
# plt.xlabel("Products")
# plt.ylabel("Quantity")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()

# ##4.Payment methods distribution
# pm = df.groupby('Payment_Method',as_index=False)['Total_cost'].sum().sort_values(by='Total_cost',ascending=False)
# plt.pie(pm['Total_cost'],labels=pm['Payment_Method'],
#         autopct="%1.2f")
# plt.title("Payment methods distribution",c='green' ,fontsize=16, fontweight='bold')

# ##5.City-wise Sales
# city_sales = df.groupby(df['City'],as_index=False)['Total_cost'].sum().sort_values(by="Total_cost",ascending=False)
# plt.bar(city_sales['City'], city_sales['Total_cost'])
# plt.title("City-wise Sales",c='green',fontsize=16, fontweight='bold')
# plt.xlabel("City")
# plt.ylabel("Total Revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()