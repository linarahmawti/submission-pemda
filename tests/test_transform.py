import pandas as pd
from utils.transform import transform_data



def test_transform_data():
    sample_data = {
        "Title": ["T-Shirt", "Unknown Product"],
        "Price": ["$50", "$20"],
        "Rating": ["4.5 / 5", "Invalid Rating"],
        "Colors": ["3 Colors", "2 Colors"],
        "Size": ["Size: M", "Size: L"],
        "Gender": ["Gender: Men", "Gender: Women"],
        "timestamp": ["2025-01-01", "2025-01-01"]
    }

    df = pd.DataFrame(sample_data)

    transformed = transform_data(df)

    assert len(transformed) == 1
    assert transformed.iloc[0]["Price"] == 800000