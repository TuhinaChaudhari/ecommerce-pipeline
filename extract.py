import requests
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

BASE_URL = "https://fakestoreapi.com"

def fetch_products():
    # fetch from BASE_URL/products
    # save raw response to data/products.json
    # log success or failure
    # return the data
    try:
        response = requests.get(f"{BASE_URL}/products", timeout=5)
        response.raise_for_status()
        data = response.json()

        with open("data/products.json","w") as f:
            json.dump(data, f, indent=2)
        logging.info(f"Fetched {len(data)} products")
        return data
    except Exception as e:
        logging.error(f"failed to fetch products: {e}")
        raise

def fetch_carts():
    # fetch from BASE_URL/carts
    # save to data/carts.json
    try:
        response = requests.get(f"{BASE_URL}/carts", timeout=5)
        response.raise_for_status()
        data = response.json()

        with open("data/carts.json","w") as f:
            json.dump(data, f, indent=2)
        logging.info(f"Fetched {len(data)} carts")
        return data
    except Exception as e:
        logging.error(f"failed to fetch carts: {e}")
        raise


def fetch_users():
    # fetch from BASE_URL/users
    # save to data/users.json
    try:
        response = requests.get(f"{BASE_URL}/users", timeout=5)
        response.raise_for_status()
        data = response.json()

        with open("data/users.json","w") as f:
            json.dump(data, f, indent=2)
        logging.info(f"Fetched {len(data)} users")
        return data
    except Exception as e:
        logging.error(f"failed to fetch users: {e}")
        raise

if __name__ == "__main__":
    fetch_products()
    fetch_carts()
    fetch_users()
