"""Тесты ЛР №13, вариант 17. Запуск: python -m unittest -v"""
import unittest

from lab13 import BrowserError, BrowserHistory, normalize_url

A, B, C, D = "https://a.kz", "https://b.kz", "https://c.kz", "https://d.kz"


class BrowserHistoryTests(unittest.TestCase):
    def setUp(self):
        self.browser = BrowserHistory()

    def visit_all(self, *urls):
        for url in urls:
            self.browser.visit(url)

    def test_01_back_and_forward(self):
        """Обычный сценарий: переходы, назад и вперёд."""
        self.visit_all(A, B, C)
        self.assertEqual(self.browser.back(), B)
        self.assertEqual(self.browser.back_stack, [A])
        self.assertEqual(self.browser.forward_stack, [C])
        self.assertEqual(self.browser.forward(), C)
        self.assertEqual(self.browser.forward_stack, [])

    def test_02_empty_history(self):
        """Пустая структура: назад и вперёд в новой вкладке."""
        self.assertIsNone(self.browser.current)
        with self.assertRaisesRegex(BrowserError, "некуда"):
            self.browser.back()
        with self.assertRaisesRegex(BrowserError, "некуда"):
            self.browser.forward()
        self.assertEqual(self.browser.top_pages(), [])

    def test_03_same_page_not_duplicated(self):
        """Повтор: переход на уже открытую страницу не дублирует историю."""
        self.visit_all(A, B)
        with self.assertRaisesRegex(BrowserError, "уже открыта"):
            self.browser.visit("b.kz/")
        self.assertEqual(self.browser.back_stack, [A])
        self.browser.visit(A)  # A -> B -> A: вернуться на A новым переходом можно
        self.assertEqual(self.browser.back_stack, [A, B])

    def test_04_new_visit_clears_forward(self):
        """Ключевое требование: новый переход очищает стек «Вперёд»."""
        self.visit_all(A, B, C)
        self.browser.back(2)
        self.assertEqual(self.browser.forward_stack, [C, B])
        cleared = self.browser.visit(D)
        self.assertEqual(cleared, 2)
        self.assertEqual(self.browser.forward_stack, [])
        self.assertEqual(self.browser.back_stack, [A])
        with self.assertRaises(BrowserError):
            self.browser.forward()

    def test_05_steps_boundaries(self):
        """Граничный случай: ровно до первой страницы можно, на шаг дальше — нет."""
        self.visit_all(A, B, C, D)
        with self.assertRaisesRegex(BrowserError, "максимум на 3"):
            self.browser.back(4)
        self.assertEqual(self.browser.current, D)  # при ошибке ничего не изменилось
        self.assertEqual(self.browser.back(3), A)
        self.assertEqual(self.browser.back_stack, [])
        for wrong in (0, -1, 1.5):
            with self.assertRaises(BrowserError):
                self.browser.forward(wrong)
        self.assertEqual(self.browser.forward(3), D)

    def test_06_url_normalization(self):
        self.assertEqual(normalize_url("Example.KZ"), "https://example.kz")
        self.assertEqual(normalize_url("http://site.kz/news/"), "http://site.kz/news")
        for bad in ["", "ftp://site.kz", "localhost", "site .kz", ".kz", "a..kz"]:
            with self.assertRaises(BrowserError):
                normalize_url(bad)

    def test_07_view_statistics(self):
        """Дополнительная функция: просмотры считаются при переходах, назад и вперёд."""
        self.visit_all(A, B, C)
        self.browser.back()  # B
        self.browser.back()  # A
        self.browser.forward()  # B
        self.assertEqual(self.browser.views[B], 3)
        self.assertEqual(self.browser.top_pages(1), [(B, 3)])
        self.assertEqual(len(self.browser.top_pages()), 3)

    def test_08_invalid_visit_keeps_state(self):
        """Неверный адрес не меняет историю."""
        self.visit_all(A, B)
        self.browser.back()
        with self.assertRaises(BrowserError):
            self.browser.visit("не адрес")
        self.assertEqual(self.browser.current, A)
        self.assertEqual(self.browser.forward_stack, [B])


if __name__ == "__main__":
    unittest.main(verbosity=2)
