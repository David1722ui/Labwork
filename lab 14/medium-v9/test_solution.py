"""Тесты ЛР №14, вариант 9. Запуск из папки с solution.py: python -m unittest -v"""
import unittest

from solution import grade


class GradeTests(unittest.TestCase):
    def test_01_normal(self):
        """Обычный случай: балл из середины каждой категории."""
        for score, expected in ((95, "A"), (82, "B"), (60, "C"), (30, "F")):
            with self.subTest(score=score):
                self.assertEqual(grade(score), expected)

    def test_02_lower_bounds(self):
        """Граничный случай: нижняя граница категорий A, B, C."""
        for score, expected in ((90, "A"), (75, "B"), (50, "C")):
            with self.subTest(score=score):
                self.assertEqual(grade(score), expected)

    def test_03_upper_bounds(self):
        """Граничный случай: верхняя граница категорий B, C, F."""
        for score, expected in ((89, "B"), (74, "C"), (49, "F")):
            with self.subTest(score=score):
                self.assertEqual(grade(score), expected)

    def test_04_scale_edges(self):
        """Граничный случай: края шкалы 0 и 100."""
        self.assertEqual(grade(0), "F")
        self.assertEqual(grade(100), "A")

    def test_05_out_of_range(self):
        """Некорректный ввод: баллы вне диапазона 0–100."""
        for bad in (-1, 101, 1000):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    grade(bad)

    def test_06_not_integer(self):
        """Некорректный ввод: дробные баллы, None, True, список."""
        for bad in (85.5, None, True, [90]):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    grade(bad)

    def test_07_string_from_input(self):
        """Творческое задание: строка из input() с целым числом баллов."""
        for text, expected in (("95", "A"), (" 75 ", "B"), ("0", "F")):
            with self.subTest(text=text):
                self.assertEqual(grade(text), expected)

    def test_08_bad_strings(self):
        """Творческое задание: строки без целого числа и вне диапазона отклоняются."""
        for bad in ("", "abc", "85.5", "-5", "101", "9 0"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    grade(bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
