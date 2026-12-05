
import datetime
import unittest

from minus_month_function import minus_month


class TestMinusMonth(unittest.TestCase):

    # Обычные случаи

    def test_middle_of_month(self):
        self.assertEqual(
            minus_month(datetime.date(2026, 3, 15), 1),
            datetime.date(2026, 2, 15)
        )

    def test_year_transition(self):
        self.assertEqual(
            minus_month(datetime.date(2026, 1, 15), 1),
            datetime.date(2025, 12, 15)
        )

    def test_zero_months(self):
        self.assertEqual(
            minus_month(datetime.date(2026, 5, 20), 0),
            datetime.date(2026, 5, 20)
        )

    def test_multiple_years(self):
        self.assertEqual(
            minus_month(datetime.date(2026, 1, 15), 13),
            datetime.date(2024, 12, 15)
        )

    def test_leap_year(self):
        self.assertEqual(
            minus_month(datetime.date(2024, 3, 29), 1),
            datetime.date(2024, 2, 29)
        )

    def test_valid_month_end(self):
        self.assertEqual(
            minus_month(datetime.date(2026, 1, 31), 1),
            datetime.date(2025, 12, 31)
        )

    def test_invalid_month_end_dates(self):
        cases = [
            (datetime.date(2026, 3, 31), 1),
            (datetime.date(2026, 3, 30), 1),
            (datetime.date(2026, 3, 29), 1),
            (datetime.date(2024, 3, 31), 1),
            (datetime.date(2026, 5, 31), 1),
            (datetime.date(2026, 12, 31), 1),
            (datetime.date(2026, 1, 31), 2),
        ]

        for source_date, months in cases:
            with self.subTest(date=source_date, months=months):
                with self.assertRaises(ValueError):
                    minus_month(source_date, months)

def check_month_end_cases():
    print("\n" + "=" * 55)
    print("ДИАГНОСТИКА ПОСЛЕДНИХ ЧИСЕЛ МЕСЯЦА")
    print("=" * 55)

    cases = [
        (datetime.date(2026, 3, 31), 1),
        (datetime.date(2026, 3, 30), 1),
        (datetime.date(2026, 3, 29), 1),
        (datetime.date(2024, 3, 31), 1),
        (datetime.date(2024, 3, 29), 1),
        (datetime.date(2026, 5, 31), 1),
        (datetime.date(2026, 12, 31), 1),
        (datetime.date(2026, 1, 31), 2),
        (datetime.date(2026, 3, 31), 2),
    ]

    for source_date, months in cases:

        total_months = (
            source_date.year * 12
            + source_date.month - 1
            - months
        )

        target_year, target_month_index = divmod(total_months, 12)
        target_month = target_month_index + 1

        print(
            f"\nИсходная дата: {source_date.strftime('%d.%m.%Y')}"
        )
        print(f"Вычитаем месяцев: {months}")
        print(f"Целевой месяц: {target_month:02}.{target_year}")

        try:
            result = minus_month(source_date, months)
            print(f"Результат: {result.strftime('%d.%m.%Y')}")

            if (result.year, result.month) != (target_year, target_month):
                print("ВНИМАНИЕ: не совпадает целевой месяц!")

        except Exception as error:
            print(f"ОШИБКА: {type(error).__name__}: {error}")


if __name__ == '__main__':
    unittest.main(exit=False, verbosity=2)
    check_month_end_cases()



