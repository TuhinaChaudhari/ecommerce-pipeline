# E-commerce ETL Pipeline

An end-to-end data engineering pipeline built with Python that extracts e-commerce data from a REST API, transforms and cleans it using Pandas, loads it into a SQLite database, and generates business reports using SQL.

## What it does
- Fetches real e-commerce data from FakeStore API
- Cleans and flattens nested JSON using Pandas
- Stores cleaned data in SQLite database
- Generates business insights using SQL queries

## Tech Stack
- Python 3, Pandas, SQLAlchemy, SQLite, Requests

## How to run
pip install pandas sqlalchemy requests
python3 main.py

## Project Structure
- extract.py - API data extraction
- transform.py - data cleaning and transformation
- load.py - database loading
- report.py - SQL business reports
- main.py - pipeline orchestrator
