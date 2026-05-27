import pandas as pd

df = pd.read_csv("supply_chain_data.csv")

revenue_by_product = df.groupby("Product type")["Revenue generated"].sum()

print(revenue_by_product.sort_values(ascending=False))

supplier_risk = df.groupby("Supplier name")["Defect rates"].mean()

print(supplier_risk.sort_values(ascending=False))
