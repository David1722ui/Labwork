"""Тесты ЛР №14, вариант 6. Запуск из папки с solution.py: python -m unittest -v"""
import unittest

from solution import convert_seconds


class ConvertSecondsTests(unittest.TestCase):
    def test_01_normal(self):
        """Обычный случай: 3725 с = 1 ч 2 мин 5 с."""
        self.assertEqual(convert_seconds(3725), (1, 2, 5))

    def test_02_zero(self):
        """Граничный случай: 0 секунд."""
        self.assertEqual(convert_seconds(0), (0, 0, 0))

    def test_03_minute_boundary(self):
        """Граничный случай: 59 и 60 секунд — переход через минуту."""
        self.assertEqual(convert_seconds(59), (0, 0, 59))
        self.assertEqual(convert_seconds(60), (0, 1, 0))

    def test_04_hour_boundary(self):
        """Граничный случай: 3599 и 3600 секунд — переход через час."""
        self.assertEqual(convert_seconds(3599), (0, 59, 59))
        self.assertEqual(convert_seconds(3600), (1, 0, 0))

    def test_05_invalid(self):
        """Некорректный ввод: отрицательное число, дробь, строка, None."""
        for bad in (-1, 1.5, "60", None):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    convert_seconds(bad)

    def test_06_more_than_day(self):
        """Дополнительный сценарий: больше суток — часы продолжают расти."""
        self.assertEqual(convert_seconds(90061), (25, 1, 1))

    def test_07_bool_rejected(self):
        """Творческое задание: True и False не принимаются как количество секунд."""
        for bad in (True, False):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    convert_seconds(bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
