import pandas as pd
import pytest

from src.reports import spending_by_category


class TestSpendingByCategory:
    def test_spending_by_category_with_data(self):
        data = {
            "Дата операции": [
                "01.02.2026 12:00:00",
                "15.03.2026 12:00:00",
                "01.04.2026 12:00:00",
            ],
            "Категория": ["Супермаркеты", "Супермаркеты", "Аптека"],
            "Сумма операции": [-1000, -500, -200],
        }
        df = pd.DataFrame(data)
        df["Дата операции"] = pd.to_datetime(
            df["Дата операции"], format="%d.%m.%Y %H:%M:%S", dayfirst=True
        )

        result = spending_by_category(df, "Супермаркеты")
        assert len(result) == 2
        assert result["Сумма операции"].abs().sum() == 1500

    def test_spending_by_category_empty(self):
        df = pd.DataFrame(columns=["Дата операции", "Категория", "Сумма операции"])
        result = spending_by_category(df, "Супермаркеты")
        assert len(result) == 0

    def test_spending_by_category_no_matches(self):
        data = {
            "Дата операции": ["01.02.2026 12:00:00"],
            "Категория": ["Аптека"],
            "Сумма операции": [-500],
        }
        df = pd.DataFrame(data)
        df["Дата операции"] = pd.to_datetime(
            df["Дата операции"], format="%d.%m.%Y %H:%M:%S", dayfirst=True
        )

        result = spending_by_category(df, "Супермаркеты")
        assert len(result) == 0

    def test_spending_by_category_raises_if_no_category(self):
        df = pd.DataFrame()
        with pytest.raises(ValueError, match="Не указана категория"):
            spending_by_category(df, None)
