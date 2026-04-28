"""
Модуль с утилитами для работы с данными.
Содержит функцию загрузки транзакций из Excel-файла.
"""

from pathlib import Path

import pandas as pd


def read_excel_operations(file_path: str = "data/operations.xlsx") -> pd.DataFrame:
    """
    Читает Excel-файл с транзакциями и возвращает DataFrame.

    Аргументы:
        file_path (str): Путь к Excel-файлу. По умолчанию "data/operations.xlsx".

    Возвращает:
        pd.DataFrame: DataFrame с транзакциями.

    Raises:
        FileNotFoundError: Если файл не найден.
    """
    if not Path(file_path).exists():
        raise FileNotFoundError(f"Файл {file_path} не найден")

    # Автоматически выбираем engine в зависимости от расширения
    if file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path, engine="openpyxl")
    else:
        df = pd.read_excel(file_path)

    return df
