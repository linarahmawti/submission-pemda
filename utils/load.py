import pandas as pd
from sqlalchemy import create_engine
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build


SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


def save_to_csv(df, filename="products.csv"):
    try:
        df.to_csv(filename, index=False)
        print(f"Data berhasil disimpan ke {filename}")

    except Exception as e:
        print(f"Error save CSV: {e}")


def save_to_postgresql(df):
    try:
        username = "postgres"
        password = "1234"
        host = "localhost"
        port = "5432"
        database = "fashion_db"

        engine = create_engine(
            f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}"
        )

        df.to_sql("fashion_products", engine, if_exists="append", index=False)

        print("Data berhasil disimpan ke PostgreSQL")

    except Exception as e:
        print(f"Error PostgreSQL: {e}")


def save_to_google_sheets(df, spreadsheet_id, range_name="Sheet1!A1"):
    try:
        creds = Credentials.from_service_account_file(
            "google-sheets-api.json",
            scopes=SCOPES
        )

        service = build("sheets", "v4", credentials=creds)

        values = [df.columns.tolist()] + df.values.tolist()

        body = {
            "values": values
        }

        service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption="RAW",
            body=body
        ).execute()

        print("Data berhasil disimpan ke Google Sheets")

    except Exception as e:
        print(f"Error Google Sheets: {e}")