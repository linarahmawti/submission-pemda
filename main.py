from utils.extract import scrape_all_products
from utils.transform import transform_data
from utils.load import save_to_csv
from utils.load import save_to_postgresql
from utils.load import save_to_google_sheets


def main():
    print("Memulai proses ETL...")

    # Extract
    raw_data = scrape_all_products()
    print(f"Total raw data: {len(raw_data)}")

    # Transform
    clean_data = transform_data(raw_data)
    print(f"Total clean data: {len(clean_data)}")

    # Load CSV
    save_to_csv(clean_data)

    # Load PostgreSQL
    print("Loading ke PostgreSQL...")
    save_to_postgresql(clean_data)

    # Load Google Sheets
    SPREADSHEET_ID = "1JWekluv6bO9EiCky7XcRR3myfVcfRKhh69DFH1QIYws"
    save_to_google_sheets(clean_data, SPREADSHEET_ID)

    print("ETL selesai!")


if __name__ == "__main__":
    main()