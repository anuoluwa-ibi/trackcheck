import pandas as pd


def clean_data(data):

    required_columns = ["song", "artist", "genre", "plays", "date"]

    if not all(column in data.columns for column in required_columns):
        raise ValueError("CSV file is missing required columns.")

    data = data.dropna(subset=required_columns)

    data["plays"] = pd.to_numeric(data["plays"], errors="coerce")
    data = data.dropna(subset=["plays"])

    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data = data.dropna(subset=["date"])

    data = data[data["plays"] >= 0]

    data = data.drop_duplicates()

    if data.empty:
        raise ValueError("No valid music records found.")

    return data