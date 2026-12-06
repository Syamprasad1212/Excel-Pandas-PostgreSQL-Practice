import pandas as pd
df=pd.read_excel("datasets/sales_data.xlsx")
print("df head:",df.head())
print("df tail:",df.tail())

print(df.shape)
print("Dataset dimensions (rows, columns):", df.shape)

print("Columns:")
print(df.columns)

print("Data types:")
print(df.dtypes)

print("Dataset information:")
print(df.info())
print("description:",df.describe())

print("Missing values in each column:")
print(df.isnull().sum())

print("duplicated rows in the dataset:",df.duplicated().sum())


print("Operations on the dataset:")

print("Average price:", df["Price"].mean())
print("Maximum price:", df["Price"].max())
print("Minimum price:", df["Price"].min())

print("Total quantity sold:", df["Quantity"].sum())

print("Total products in each category:", df["Category"].value_counts())

print("Total orders by city:", df[df["City"]=="Hyderabad"])

