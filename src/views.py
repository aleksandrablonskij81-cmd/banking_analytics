"""
Модуль для веб-страницы "Главная".
Содержит функции для генерации JSON-ответа.
"""

import datetime
from typing import Any, Dict, List

import pandas as pd

from src.utils import read_excel_operations


def get_greeting() -> str:
    """
    Возвращает приветствие в зависимости от текущего времени.
    """
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        return "Доброе утро"
    elif 12 <= hour < 18:
        return "Добрый день"
    elif 18 <= hour < 23:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


def get_cards_info(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """
    Возвращает информацию по каждой карте:
    - последние 4 цифры
    - общая сумма расходов
    - кешбэк (1 рубль на каждые 100 рублей)
    """
    # Проверка на пустой DataFrame или отсутствие колонки
    if df.empty or "Номер карты" not in df.columns:
        return []

    cards_info = []

    for card, group in df.groupby("Номер карты"):
        if pd.isna(card) or card == "":
            continue

        # Оставляем только расходы (сумма операции < 0)
        expenses = group[group["Сумма операции"] < 0]["Сумма операции"].sum()
        total_spent = abs(expenses)

        # Кешбэк: 1 рубль за каждые 100 рублей
        cashback = round(total_spent / 100, 2)

        # Последние 4 цифры карты
        card_str = str(card).strip()
        last_digits = card_str[-4:] if len(card_str) >= 4 else card_str

        cards_info.append(
            {
                "last_digits": last_digits,
                "total_spent": round(total_spent, 2),
                "cashback": cashback,
            }
        )

    return cards_info


def get_top_transactions(df: pd.DataFrame, top_n: int = 5) -> List[Dict[str, Any]]:
    """
    Возвращает топ-N транзакций по сумме платежа.
    """
    # Проверка на пустой DataFrame или отсутствие колонки
    if df.empty or "Сумма операции" not in df.columns:
        return []

    # Сортируем по абсолютной сумме операции
    df_sorted = df.sort_values("Сумма операции", key=abs, ascending=False)
    top = []

    for _, row in df_sorted.head(top_n).iterrows():
        date_val = row["Дата операции"]
        if isinstance(date_val, pd.Timestamp):
            date = date_val.strftime("%d.%m.%Y")
        else:
            date = str(date_val)[:10]

        amount = abs(round(row["Сумма операции"], 2))
        category = row["Категория"] if pd.notna(row["Категория"]) else "Без категории"
        description = (
            row["Описание"][:50] if pd.notna(row["Описание"]) else "Нет описания"
        )

        top.append(
            {
                "date": date,
                "amount": amount,
                "category": category,
                "description": description,
            }
        )

    return top


def get_currency_rates() -> List[Dict[str, Any]]:
    """
    Возвращает курсы валют (заглушка).
    В реальном проекте здесь будет запрос к API.
    """
    return [{"currency": "USD", "rate": 92.5}, {"currency": "EUR", "rate": 100.3}]


def get_stock_prices() -> List[Dict[str, Any]]:
    """
    Возвращает цены акций S&P500 (заглушка).
    """
    return [
        {"stock": "AAPL", "price": 175.50},
        {"stock": "AMZN", "price": 178.20},
        {"stock": "GOOGL", "price": 140.80},
        {"stock": "MSFT", "price": 420.50},
        {"stock": "TSLA", "price": 175.00},
    ]


def main_page(date_time_str: str = None) -> Dict[str, Any]:
    """
    Главная функция для страницы "Главная".
    Принимает дату и время в формате 'YYYY-MM-DD HH:MM:SS'.
    Возвращает JSON-ответ.
    """
    # Загружаем данные
    df = read_excel_operations()

    # Преобразуем дату операции в datetime
    df["Дата операции"] = pd.to_datetime(
        df["Дата операции"], format="%d.%m.%Y %H:%M:%S", dayfirst=True
    )

    # Если передана дата — фильтруем до неё
    if date_time_str:
        filter_date = pd.to_datetime(date_time_str.split()[0])
        df = df[df["Дата операции"] <= filter_date]

    # С начала текущего месяца
    now = pd.Timestamp.now()
    start_of_month = now.replace(day=1, hour=0, minute=0, second=0)
    df = df[df["Дата операции"] >= start_of_month]

    # Если данных нет — берём все транзакции (без фильтрации по месяцу)
    if len(df) == 0:
        df = read_excel_operations()
        df["Дата операции"] = pd.to_datetime(
            df["Дата операции"], format="%d.%m.%Y %H:%M:%S", dayfirst=True
        )

    result = {
        "greeting": get_greeting(),
        "cards": get_cards_info(df),
        "top_transactions": get_top_transactions(df, 5),
        "currency_rates": get_currency_rates(),
        "stock_prices": get_stock_prices(),
    }

    return result


if __name__ == "__main__":
    # Для тестирования
    import json

    print(json.dumps(main_page(), ensure_ascii=False, indent=2))
