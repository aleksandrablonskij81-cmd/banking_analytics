"""
Простой поиск по транзакциям.
Пользователь вводит слово, программа находит все транзакции с этим словом
в описании.
"""

import pandas as pd

from src.utils import read_excel_operations


def search_transactions(df: pd.DataFrame, search_word: str) -> pd.DataFrame:
    """
    Ищет транзакции, где в описании есть заданное слово.

    Аргументы:
        df (pd.DataFrame): DataFrame с транзакциями.
        search_word (str): Слово для поиска.

    Возвращает:
        pd.DataFrame: Отфильтрованный DataFrame.
    """
    # Приводим к нижнему регистру для поиска без учёта регистра
    mask = (df["Описание"].str.lower()
            .str.contains(search_word.lower(), na=False))
    return df[mask]


def main():
    """Основная функция программы."""
    print("\n" + "=" * 50)
    print("ПРОСТОЙ ПОИСК ПО ТРАНЗАКЦИЯМ")
    print("=" * 50)

    # Загружаем данные
    print("\nЗагрузка транзакций...")
    df = read_excel_operations()
    print(f"✅ Загружено {len(df)} транзакций")

    # Спрашиваем слово для поиска
    search_word = input("\nВведите слово для поиска: ").strip()

    if not search_word:
        print("❌ Вы не ввели слово")
        return

    # Ищем
    print(f"\n🔍 Ищем транзакции со словом '{search_word}'...")
    result = search_transactions(df, search_word)

    # Выводим результат
    print(f"\n✅ Найдено {len(result)} транзакций:\n")

    if len(result) == 0:
        print("Ничего не найдено.")
        return

    # Выводим первые 10 найденных транзакций
    for i, row in result.head(10).iterrows():
        date = (
            row["Дата операции"][:10] if pd.notna(row["Дата операции"]) else "Нет даты"
        )
        desc = row["Описание"][:50] if pd.notna(row["Описание"]) else "Нет описания"
        amount = row["Сумма операции"] if pd.notna(row["Сумма операции"]) else 0
        print(f"{i + 1}. {date} - {desc}")
        print(f"   Сумма: {amount} руб.\n")

    if len(result) > 10:
        print(f"... и ещё {len(result) - 10} транзакций.")


if __name__ == "__main__":
    main()
