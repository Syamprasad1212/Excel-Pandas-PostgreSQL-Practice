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

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database()"))
        print("Connected to:", result.scalar())

except Exception as e:
    print("Connection failed:", e)