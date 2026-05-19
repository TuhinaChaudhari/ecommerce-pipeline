import pandas as pd
from sqlalchemy import create_engine, text
import logging

logging.basicConfig(
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)
engine = create_engine("sqlite:///data/ecommerce.db")

def load_products():
    df = pd.read_csv("data/products_clean.csv")
    df.to_sql("products", engine, if_exists = "replace", index = False)
    logging.info(f"Loaded {len(df)} products into database")

def load_carts():
    df = pd.read_csv("data/carts_clean.csv")
    df.to_sql("carts", engine, if_exists = "replace", index = False)
    logging.info(f"Loaded {len(df)} carts into database")


def load_users():
    df = pd.read_csv("data/users_clean.csv")
    df.to_sql("users", engine, if_exists = "replace", index = False)
    logging.info(f"Loaded {len(df)} users into database")



if __name__ == "__main__":
    load_products()
    load_carts()
    load_users()
