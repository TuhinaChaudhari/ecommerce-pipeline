from extract import fetch_products, fetch_carts, fetch_users
from transform import transform_products, transform_carts, transform_users
from load import load_products, load_carts, load_users
from report import revenue_by_category, top_products, active_users, avg_quantity_per_product
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

if __name__ == "__main__":
    logging.info("Starting pipeline...")
    
    # step 1 - extract
    fetch_products()
    fetch_carts()
    fetch_users()
    
    # step 2 - transform
    transform_products()
    transform_carts()
    transform_users()
    
    # step 3 - load
    load_products()
    load_carts()
    load_users()
    
    # step 4 - report
    revenue_by_category()
    top_products()
    active_users()
    avg_quantity_per_product()
    
    logging.info("Pipeline complete!")