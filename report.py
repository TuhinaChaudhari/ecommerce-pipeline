import pandas as pd
from sqlalchemy import create_engine, text
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

engine = create_engine("sqlite:///data/ecommerce.db")

def run_query(query):
    with engine.connect() as conn:
        df = pd.read_sql(text(query), conn)
    return df

def revenue_by_category():
    query = """
        SELECT 
            p.category,
            ROUND(SUM(p.price * c.product_qty), 2) as total_revenue
        FROM carts c
        JOIN products p ON c.product_id = p.id
        GROUP BY p.category
        ORDER BY total_revenue DESC
    """
    df = run_query(query)
    logging.info("Revenue by category:")
    print(df)
    return df

def top_products():
    query = """
        SELECT p.title, SUM(c.product_qty) as total_quantity
        FROM products p
        JOIN carts c ON c.product_id = p.id
        GROUP BY p.title
        ORDER BY total_quantity DESC
        LIMIT 5
    """
    df = run_query(query)
    logging.info("Top 5 products by quantity:")
    print(df)
    return df

def active_users():
    query = """
        SELECT u.firstname, u.lastname, COUNT(c.id) as order_count
        FROM users u
        JOIN carts c ON u.id = c.userId
        GROUP BY u.id, u.firstname, u.lastname
        ORDER BY order_count DESC
    """
    df = run_query(query)
    logging.info("Most active users:")
    print(df)
    return df

def avg_quantity_per_product():
    query = """
        SELECT p.title, ROUND(AVG(c.product_qty), 2) as avg_quantity
        FROM carts c
        JOIN products p ON c.product_id = p.id
        GROUP BY p.title
        ORDER BY avg_quantity DESC
    """
    df = run_query(query)
    logging.info("Average quantity per product:")
    print(df)
    return df

if __name__ == "__main__":
    revenue_by_category()
    top_products()
    active_users()
    avg_quantity_per_product()