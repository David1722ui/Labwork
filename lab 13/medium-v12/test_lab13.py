"""Тесты ЛР №13, вариант 12. Запуск: python -m unittest -v"""
import unittest

from lab13 import LOG_SIZE, MAX_TEXT, SupportDesk, SupportError


class SupportDeskTests(unittest.TestCase):
    def setUp(self):
        self.desk = SupportDesk(clock=lambda: "12:00:00")

    def test_01_fifo_order(self):
        """Обычный сценарий: заявки обрабатываются в порядке поступления."""
        self.desk.add("Нет интернета в 204", "1")
        self.desk.add("Не печатает принтер", "2")
        self.desk.add("Забыл пароль", "4")
        self.assertEqual([self.desk.process_next()["id"] for _ in range(3)], [1, 2, 3])

    def test_02_empty_queue(self):
        """Пустая структура: обработка, просмотр и статистика при пустой очереди."""
        with self.assertRaisesRegex(SupportError, "Очередь пуста"):
            self.desk.process_next()
        self.assertEqual(self.desk.waiting(), [])
        self.assertEqual(self.desk.stats()[1], 0)

    def test_03_duplicate_waiting_ticket(self):
        """Повтор: та же заявка, пока она ждёт в очереди, не принимается."""
        self.desk.add("Нет интернета в 204", "Сеть")
        with self.assertRaisesRegex(SupportError, "уже ждёт"):
            self.desk.add("  нет  интернета в 204 ", "сеть")
        self.assertEqual(len(self.desk.queue), 1)
        self.desk.process_next()
        self.desk.add("Нет интернета в 204", "Сеть")  # после обработки можно снова
        self.assertEqual(len(self.desk.queue), 1)

    def test_04_wrong_category_and_text(self):
        """Отсутствующий элемент: нет такой категории, пустое описание."""
        for category in ["5", "0", "Кофе", ""]:
            with self.assertRaisesRegex(SupportError, "Нет такой категории"):
                self.desk.add("Проблема", category)
        with self.assertRaisesRegex(SupportError, "пустым"):
            self.desk.add("   ", "1")
        self.assertEqual(self.desk.waiting(), [])

    def test_05_text_length_boundary(self):
        """Граничный случай: 200 символов можно, 201 — нельзя."""
        self.assertEqual(len(self.desk.add("а" * MAX_TEXT, "1")["text"]), MAX_TEXT)
        with self.assertRaisesRegex(SupportError, "длиннее"):
            self.desk.add("б" * (MAX_TEXT + 1), "1")

    def test_06_stats_by_category(self):
        """Подсчёт выполненных заявок по категориям."""
        self.desk.add("Нет интернета", "Сеть")
        self.desk.add("Не грузится сайт", "Сеть")
        self.desk.add("Сломалась мышь", "Оборудование")
        self.desk.add("Нужен доступ к папке", "Доступ")
        for _ in range(3):
            self.desk.process_next()
        by_category, total = self.desk.stats()
        self.assertEqual(by_category, {"Сеть": 2, "Оборудование": 1, "Программы": 0, "Доступ": 0})
        self.assertEqual(total, 3)
        self.assertEqual(len(self.desk.waiting()), 1)

    def test_07_last_ticket_leaves_empty_queue(self):
        """Граничный случай: после обработки последней заявки очередь пуста."""
        self.desk.add("Одна заявка", "3")
        self.desk.process_next()
        with self.assertRaises(SupportError):
            self.desk.process_next()

    def test_08_category_by_number_or_name(self):
        self.assertEqual(SupportDesk.resolve_category("3"), "Программы")
        self.assertEqual(SupportDesk.resolve_category(" ДОСТУП "), "Доступ")

    def test_09_log_keeps_last_entries(self):
        """Дополнительная функция: журнал хранит только последние 20 событий."""
        for number in range(25):
            self.desk.add(f"Заявка {number}", "1")
        log = self.desk.history()
        self.assertEqual(len(log), LOG_SIZE)
        self.assertIn("Заявка 5", log[0])  # события 0–4 вытеснены
        self.assertIn("Заявка 24", log[-1])

    def test_10_ids_keep_growing(self):
        """Номера заявок не повторяются даже после обработки."""
        self.desk.add("Первая", "1")
        self.desk.process_next()
        self.assertEqual(self.desk.add("Вторая", "1")["id"], 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
