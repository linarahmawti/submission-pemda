import pandas as pd
from utils.extract import scrape_page



def test_scrape_page():
    url = "https://fashion-studio.dicoding.dev/page1"

    result = scrape_page(url)

    assert isinstance(result, list)