import pandas as pd
from sqlalchemy import create_engine

# Database configuration
DB_USER = "postgres"
DB_PASSWORD = "#Syam123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "sales_db"

# Create database connection
connection_url = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(connection_url)

# Read Excel file
df = pd.read_excel("datasets/sales_data.xlsx")

print("Excel data:")
print(df.head())

# Import DataFrame into PostgreSQL
df.to_sql(
    "sales",
    engine,
    if_exists="replace",
    index=False
)

print("Excel data imported into PostgreSQL successfully!")