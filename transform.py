import pandas as pd
import json

def transform_products():
    with open("data/products.json") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    print(df.columns)
    print(df.head(2))
    df["rating_rate"] = df["rating"].apply(lambda x: x["rate"])
    df["rating_count"] = df["rating"].apply(lambda x: x["count"])
    df = df.drop(columns= ["rating", "image", "description"])

    print(df.isnull().sum())
    df.to_csv("data/products_clean.csv", index=False)

    return df

def transform_carts():
    with open("data/carts.json") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    
    df = df.explode("products").reset_index(drop=True)

    df["product_id"] = df["products"].apply(lambda x: x["productId"])
    df["product_qty"] = df["products"].apply(lambda x: x["quantity"])

    df = df.drop(columns=["products", "__v"])
    df["date"] = pd.to_datetime(df["date"]).dt.date


    print(df.isnull().sum())
    print(df.head(5))
    print(df.shape)

    df.to_csv("data/carts_clean.csv", index=False)

    return df


def transform_users():
    with open("data/users.json") as f:
        data = json.load(f)
        df = pd.DataFrame(data)
        
        df["city"] = df["address"].apply(lambda x: x["city"])
        df["zipcode"] = df["address"].apply(lambda x: x["zipcode"])

        df["firstname"] = df["name"].apply(lambda x: x["firstname"])
        df["lastname"] = df["name"].apply(lambda x: x["lastname"])

        df = df.drop(columns=["username", "password", "name", "address", "__v", "phone"])

        print(df.isnull().sum())
        print(df.head(3))
        df.to_csv("data/users_clean.csv", index=False)

        return df



transform_users()
#transform_carts()
#transform_products()