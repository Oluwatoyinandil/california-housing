import pandas as pd
import os
RAW_DATA_PATH = os.path.join("data", "raw", "housing.csv")

def load_data(path=RAW_DATA_PATH):
    df = pd.read_csv(path)
    print(f"Données chargées : {df.shape[0]} lignes, {df.shape[1]} colonnes")
    return df

def preview_data(df):
    print(df.head())
    print(df.info())
    print(df.describe())

if __name__ == "__main__":
    df = load_data()
    preview_data(df)

