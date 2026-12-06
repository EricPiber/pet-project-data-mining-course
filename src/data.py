import pandas as pd

DATA_PATH = "data/raw/Pet_Project_Data.csv"


def load_data(path=DATA_PATH):
    df = pd.read_csv(path)

    # parsing timestamps (DD/MM/YYYY HH:MM:SS)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"], format="%d/%m/%Y %H:%M:%S")

    df["Assistant"] = df["Assistant"].str.strip()
    df["Category"] = df["Category"].str.strip()

    # converting to numeric type
    df["Satisfaction"] = pd.to_numeric(df["Satisfaction"])

    assert df["Satisfaction"].between(1, 10).all()
    assert (
        df[["Timestamp", "Assistant", "Category", "Satisfaction"]].notna().all().all()
    )

    return df
