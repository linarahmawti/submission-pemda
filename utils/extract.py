import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

BASE_URL = "https://fashion-studio.dicoding.dev"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_page(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        products = soup.find_all("div", class_="collection-card")

        data = []

        for product in products:

            try:
                title = product.find("h3", class_="product-title").text.strip()
            except:
                title = None

            try:
                price = product.find("span", class_="price").text.strip()
            except:
                price = None

            details = product.find_all("p")

            try:
                rating = details[0].text.strip()
            except:
                rating = None

            try:
                colors = details[1].text.strip()
            except:
                colors = None

            try:
                size = details[2].text.strip()
            except:
                size = None

            try:
                gender = details[3].text.strip()
            except:
                gender = None

            data.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Colors": colors,
                "Size": size,
                "Gender": gender,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

        return data

    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return []


def scrape_all_products():

    all_data = []

    for page in range(1, 51):

        if page == 1:
            url = BASE_URL
        else:
            url = f"{BASE_URL}/page{page}"

        print(f"Scraping page {page}...")

        page_data = scrape_page(url)

        all_data.extend(page_data)

    return pd.DataFrame(all_data)