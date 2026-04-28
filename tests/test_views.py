from unittest.mock import MagicMock, patch

import pandas as pd


from src.views import get_cards_info, get_greeting, get_top_transactions, main_page


class TestGetGreeting:
    """Тесты для функции get_greeting."""

    def test_greeting_returns_string(self):
        result = get_greeting()
        assert isinstance(result, str)
        assert result in ["Доброе утро", "Добрый день", "Добрый вечер", "Доброй ночи"]


class TestGetCardsInfo:
    """Тесты для функции get_cards_info."""

    def test_cards_info_empty(self):
        df = pd.DataFrame()
        result = get_cards_info(df)
        assert result == []

    def test_cards_info_with_data(self):
        data = {
            "Номер карты": ["1234", "5678"],
            "Сумма операции": [-100, -200],
            "Категория": ["Еда", "Транспорт"],
            "Описание": ["Магнит", "Такси"],
        }
        df = pd.DataFrame(data)
        result = get_cards_info(df)
        assert len(result) == 2
        assert result[0]["last_digits"] == "1234"
        assert result[0]["total_spent"] == 100
        assert result[0]["cashback"] == 1.0


class TestGetTopTransactions:
    """Тесты для функции get_top_transactions."""

    def test_top_transactions_empty(self):
        df = pd.DataFrame()
        result = get_top_transactions(df)
        assert result == []

    def test_top_transactions_with_data(self):
        data = {
            "Дата операции": ["01.01.2024", "02.01.2024", "03.01.2024"],
            "Сумма операции": [-1000, -500, -2000],
            "Категория": ["Еда", "Еда", "Еда"],
            "Описание": ["Магнит", "Пятёрочка", "Ашан"],
        }
        df = pd.DataFrame(data)
        result = get_top_transactions(df, top_n=2)
        assert len(result) == 2
        assert result[0]["amount"] == 2000
        assert result[1]["amount"] == 1000


class TestMainPage:
    """Тесты для функции main_page."""

    @patch("src.views.read_excel_operations")
    def test_main_page_returns_dict(self, mock_read):
        mock_df = pd.DataFrame(
            {
                "Номер карты": ["1234"],
                "Сумма операции": [-100],
                "Дата операции": ["01.01.2024 12:00:00"],
                "Категория": ["Еда"],
                "Описание": ["Магнит"],
            }
        )
        mock_read.return_value = mock_df

        result = main_page()
        assert isinstance(result, dict)
        assert "greeting" in result
        assert "cards" in result
        assert "top_transactions" in result
        assert "currency_rates" in result
        assert "stock_prices" in result
