revenue_collected = (df.groupby("Category",as_index=False)["Total_cost"].sum().sort_values(by="Total_cost",ascending=False)).first()
high_rev_cat = revenue_collected["Category"].iloc[0]
print(f"Heighest revenue collected = {high_rev_cat}")