"""
Модуль для отчёта "Траты по категории".
"""

from typing import Optional

import pandas as pd

from src.utils import read_excel_operations


def spending_by_category(
    df: pd.DataFrame = None, category: str = None, date: Optional[str] = None
) -> pd.DataFrame:
    """
    Возвращает траты по заданной категории за последние 3 месяца.
    """
    if df is None:
        df = read_excel_operations()
        df["Дата операции"] = pd.to_datetime(
            df["Дата операции"], format="%d.%m.%Y %H:%M:%S", dayfirst=True
        )

    if category is None:
        raise ValueError("Не указана категория")

    if date is None:
        end_date = pd.Timestamp.now().normalize()
    else:
        end_date = pd.to_datetime(date)

    start_date = end_date - pd.DateOffset(months=3)

    mask = (df["Дата операции"] >= start_date) & (df["Дата операции"] <= end_date)
    mask_category = df["Категория"] == category
    filtered = df[mask & mask_category]

    filtered = filtered[filtered["Сумма операции"] < 0]

    return filtered


if __name__ == "__main__":
    result = spending_by_category(category="Супермаркеты")
    print(f"Найдено {len(result)} транзакций")
    print(f"Общая сумма: {result['Сумма операции'].abs().sum():.2f} руб.")
