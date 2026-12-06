# Excel, Pandas & PostgreSQL Practice

A hands-on Python learning project covering Excel data handling, data cleaning, analysis, and PostgreSQL integration.

## Topics Covered

- Reading and exploring Excel files using Pandas
- Handling missing values and duplicate records
- Filtering and cleaning datasets
- Grouping and aggregating data
- Reading multiple Excel sheets
- Exporting cleaned data and reports to Excel
- Connecting Python to PostgreSQL using SQLAlchemy
- Importing Excel data into PostgreSQL
- Running SQL queries and loading results into Pandas

## Technologies Used

- Python
- Pandas
- PostgreSQL
- pgAdmin
- SQLAlchemy
- psycopg2
- OpenPyXL

## Project Workflow

Excel Dataset → Pandas → Data Cleaning → PostgreSQL → SQL Queries → Pandas → Excel Reports

## Setup

Install the required libraries:

```bash
pip install pandas openpyxl sqlalchemy psycopg2-binary
```

Update the database connection settings in the relevant Python scripts before running them.

## Project Structure

- `datasets/` — Input Excel dataset
- `outputs/` — Cleaned datasets and generated reports
- Python scripts — Individual learning exercises

## Learning Outcome

Practiced an end-to-end data workflow using Excel, Pandas, and PostgreSQL, including transferring data between Python and a relational database.