import pandas as pd

def clean_catalog():
    df = pd.read_csv("data/shl_catalog_raw.csv")

    df["name"] = df["name"].fillna("SHL Assessment")
    df["description"] = df["description"].fillna("")
    df = df[df["name"].str.lower() != "nan"]

    df.drop_duplicates(subset=["url"], inplace=True)

    df.to_csv("data/shl_catalog.csv", index=False)
    print("Clean catalog size:", len(df))

if __name__ == "__main__":
    clean_catalog()
