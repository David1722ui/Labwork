"""Тесты ЛР №14, вариант 19. Запуск из папки с solution.py: python -m unittest -v"""
import unittest

from solution import Booking

ALL_SEATS = list(range(1, 11))


class BookingTests(unittest.TestCase):
    def setUp(self):
        # Перед КАЖДЫМ тестом — новый зал на 10 мест, поэтому тесты не зависят друг от друга
        self.hall = Booking(10)

    def test_01_normal(self):
        """Обычный случай: бронь места 5."""
        self.hall.book(5)
        self.assertTrue(self.hall.is_booked(5))
        self.assertFalse(self.hall.is_booked(6))
        self.assertEqual(len(self.hall.free_seats()), 9)

    def test_02_first_and_last_seat(self):
        """Граничный случай: первое и последнее место зала."""
        self.hall.book(1)
        self.hall.book(10)
        self.assertEqual(self.hall.free_seats(), list(range(2, 10)))

    def test_03_out_of_range(self):
        """Граничный случай: номера 0, 11 и -1 — за пределами зала."""
        for seat in (0, 11, -1):
            with self.subTest(seat=seat):
                with self.assertRaises(ValueError):
                    self.hall.book(seat)
        self.assertEqual(self.hall.free_seats(), ALL_SEATS)

    def test_04_double_booking(self):
        """Запрет повторного бронирования: место остаётся занятым один раз."""
        self.hall.book(3)
        with self.assertRaises(ValueError):
            self.hall.book(3)
        self.assertTrue(self.hall.is_booked(3))
        self.assertEqual(len(self.hall.free_seats()), 9)

    def test_05_invalid_input(self):
        """Некорректный ввод: номер не целое число; зал без мест."""
        for bad in (2.5, "3", None, True):
            with self.subTest(seat=bad):
                with self.assertRaises(ValueError):
                    self.hall.book(bad)
        for bad in (0, -5, 2.5):
            with self.subTest(size=bad):
                with self.assertRaises(ValueError):
                    Booking(bad)

    def test_06_full_hall(self):
        """Дополнительный сценарий: зал заполнен — свободных мест нет, бронь невозможна."""
        for seat in ALL_SEATS:
            self.hall.book(seat)
        self.assertEqual(self.hall.free_seats(), [])
        with self.assertRaises(ValueError):
            self.hall.book(7)

    def test_07_new_hall_is_empty(self):
        """Независимость тестов: брони из других тестов сюда не попадают."""
        self.assertEqual(self.hall.free_seats(), ALL_SEATS)

    def test_08_book_many(self):
        """Творческое задание: группа мест бронируется одним вызовом."""
        self.hall.book_many([4, 5, 6])
        for seat in (4, 5, 6):
            self.assertTrue(self.hall.is_booked(seat))
        self.assertEqual(len(self.hall.free_seats()), 7)

    def test_09_book_many_all_or_nothing(self):
        """Творческое задание: если одно место занято, не бронируется ни одно."""
        self.hall.book(5)
        with self.assertRaises(ValueError):
            self.hall.book_many([4, 5, 6])
        self.assertFalse(self.hall.is_booked(4))
        self.assertFalse(self.hall.is_booked(6))
        self.assertEqual(len(self.hall.free_seats()), 9)

    def test_10_book_many_bad_request(self):
        """Творческое задание: пустая заявка, повтор места, место вне зала."""
        for bad in ([], [3, 3], [9, 10, 11], [2, "3"]):
            with self.subTest(seats=bad):
                with self.assertRaises(ValueError):
                    self.hall.book_many(bad)
        self.assertEqual(self.hall.free_seats(), ALL_SEATS)


if __name__ == "__main__":
    unittest.main(verbosity=2)
