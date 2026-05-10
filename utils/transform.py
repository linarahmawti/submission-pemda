import pandas as pd

EXCHANGE_RATE = 16000


def clean_price(price):
    try:
        if pd.isna(price):
            return None

        if "Price Unavailable" in str(price):
            return None

        price = str(price).replace("$", "").strip()
        price = float(price)

        return int(price * EXCHANGE_RATE)

    except:
        return None


def clean_rating(rating):
    try:
        if pd.isna(rating):
            return None

        rating = str(rating)

        if "Invalid Rating" in rating:
            return None

        rating = rating.replace("Rating: ⭐", "")
        rating = rating.replace("/ 5", "")
        rating = rating.replace(",", ".")
        rating = rating.strip()

        return float(rating)

    except:
        return None


def clean_colors(colors):
    try:
        if pd.isna(colors):
            return None

        colors = str(colors).replace("Colors", "").strip()

        return int(colors)

    except:
        return None


def clean_size(size):
    try:
        if pd.isna(size):
            return None

        return str(size).replace("Size:", "").strip()

    except:
        return None


def clean_gender(gender):
    try:
        if pd.isna(gender):
            return None

        return str(gender).replace("Gender:", "").strip()

    except:
        return None


def transform_data(df):
    try:
        df = df.copy()

        df["Price"] = df["Price"].apply(clean_price)
        df["Rating"] = df["Rating"].apply(clean_rating)
        df["Colors"] = df["Colors"].apply(clean_colors)
        df["Size"] = df["Size"].apply(clean_size)
        df["Gender"] = df["Gender"].apply(clean_gender)

        df = df[df["Title"] != "Unknown Product"]

        df = df.dropna()
        df = df.drop_duplicates()

        df["Price"] = df["Price"].astype(int)
        df["Rating"] = df["Rating"].astype(float)
        df["Colors"] = df["Colors"].astype(int)

        return df

    except Exception as e:
        print(f"Error transforming data: {e}")
        return pd.DataFrame()