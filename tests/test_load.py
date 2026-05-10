import pandas as pd
import os
from utils.load import save_to_csv



def test_save_to_csv():
    df = pd.DataFrame({
        "Title": ["T-Shirt"],
        "Price": [800000]
    })

    filename = "test_products.csv"

    save_to_csv(df, filename)

    assert os.path.exists(filename)

    os.remove(filename)