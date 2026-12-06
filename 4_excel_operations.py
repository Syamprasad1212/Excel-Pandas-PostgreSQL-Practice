import pandas as pd

df = pd.read_excel(
    "datasets/sales_data.xlsx",
    sheet_name="Sheet1",
)

print(df.head())

sheets=pd.read_excel("datasets/sales_data.xlsx", sheet_name=None)

print("All sheets:",sheets.keys())

print("Data from Sheet1:",sheets["Sheet1"])

summary = df.groupby("Category").agg(
    Total_Quantity=("Quantity", "sum"),
    Average_Price=("Price", "mean")
).reset_index()

with pd.ExcelWriter("outputs/sales_report.xlsx") as writer:
    df.to_excel(writer, sheet_name="Sales_Data", index=False)
    summary.to_excel(writer, sheet_name="Category_Summary", index=False)

print("Excel report created successfully!")