import pandas as pd
from sqlalchemy import create_engine, text

DB_USER = "postgres"
DB_PASSWORD = "#Syam123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "sales_db"

connection_url = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(connection_url)

# Execute SQL query and load results into Pandas
query = """
SELECT
    "Category",
    COUNT(*) AS Total_Orders,
    SUM("Quantity") AS Total_Quantity,
    AVG("Price") AS Average_Price
FROM sales
GROUP BY "Category"
ORDER BY Total_Quantity DESC;
"""

df = pd.read_sql(text(query), engine)

print("Category-wise sales analysis:")
print(df)

df.to_excel(
    "outputs/category_sales_report.xlsx",
    index=False
)

print("SQL results exported to Excel successfully!")