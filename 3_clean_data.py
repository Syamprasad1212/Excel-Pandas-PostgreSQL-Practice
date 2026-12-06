import pandas as pd
df=pd.read_excel("datasets/sales_data.xlsx")
print("Data frame:",df)

print("Missing values:",df.isnull().sum())

print("Duplicated rows:",df.duplicated().sum())

print("It displayes even one col missing",df[df.isnull().any(axis= 1)])

df["Price"]=df["Price"].fillna(df["Price"].mean())

print(df["Price"])

print("removing rows with missing values:",df.dropna(subset=["Product"]))

print(df[df["Order_ID"].duplicated(keep=False)])

print("Find Invalid using flitering",df[df["Quantity"]<=0])


df = df.dropna(subset=["Product"])

df = df.drop_duplicates(subset=["Order_ID"], keep="first")

df = df[df["Quantity"] > 0]

df.to_excel("outputs/cleaned_sales_data.xlsx", index=False)

print("Cleaned data exported successfully!")