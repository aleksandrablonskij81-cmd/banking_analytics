import pandas as pd


from src.utils import read_excel_operations


def test_read_excel_operations():
    df = read_excel_operations()
    assert isinstance(df, pd.DataFrame)
    assert len(df) > 0
    assert "Категория" in df.columns
