"""Тесты ЛР №13, вариант 6. Запуск: python -m unittest -v"""
import json
import os
import tempfile
import unittest

from lab13 import PhoneBook, PhoneBookError, normalize_name


class PhoneBookTests(unittest.TestCase):
    def setUp(self):
        self.book = PhoneBook()

    def test_01_add_and_find(self):
        """Обычный сценарий: добавить контакт и найти его."""
        self.book.add("Алия Сапарова", "+7 (701) 123-45-67")
        self.assertEqual(self.book.find("алия сапарова"), ("Алия Сапарова", "+77011234567"))

    def test_02_empty_book(self):
        """Пустая структура: просмотр, поиск и удаление в пустой книге."""
        self.assertEqual(self.book.all_contacts(), [])
        with self.assertRaises(PhoneBookError):
            self.book.find("Дамир")
        with self.assertRaises(PhoneBookError):
            self.book.delete("Дамир")

    def test_03_duplicate(self):
        """Повтор: то же имя в другом регистре и с лишними пробелами не добавляется."""
        self.book.add("Дамир", "87017654321")
        with self.assertRaisesRegex(PhoneBookError, "уже есть"):
            self.book.add("  ДАМИР ", "87010000000")
        self.assertEqual(self.book.all_contacts(), [("Дамир", "87017654321")])

    def test_04_missing_contact(self):
        """Отсутствующий элемент: изменение и удаление несуществующего контакта."""
        self.book.add("Дамир", "87017654321")
        with self.assertRaisesRegex(PhoneBookError, "не найден"):
            self.book.update("Ерлан", "87010000000")
        with self.assertRaisesRegex(PhoneBookError, "не найден"):
            self.book.delete("Ерлан")
        self.assertEqual(len(self.book.contacts), 1)

    def test_05_phone_length_boundaries(self):
        """Граничный случай: в номере от 10 до 15 цифр."""
        with self.assertRaises(PhoneBookError):
            self.book.add("Девять", "123456789")  # 9 цифр
        self.assertEqual(self.book.add("Десять", "1234567890"), "Десять")  # 10
        self.assertEqual(self.book.add("Пятнадцать", "123456789012345"), "Пятнадцать")  # 15
        with self.assertRaises(PhoneBookError):
            self.book.add("Шестнадцать", "1234567890123456")  # 16

    def test_06_update_and_delete(self):
        """Изменение и удаление существующего контакта."""
        self.book.add("Дамир", "87017654321")
        self.book.update("дамир", "+7 701 111 22 33")
        self.assertEqual(self.book.find("Дамир")[1], "+77011112233")
        self.assertEqual(self.book.delete("Дамир"), ("Дамир", "+77011112233"))
        self.assertEqual(self.book.all_contacts(), [])

    def test_07_invalid_input(self):
        """Неверный ввод: пустое имя, буквы в телефоне, «+» в середине."""
        for name, phone in [("", "87017654321"), ("Ира", ""), ("Ира", "8701abc4321"), ("Ира", "8701+7654321")]:
            with self.assertRaises(PhoneBookError):
                self.book.add(name, phone)
        self.assertEqual(self.book.contacts, {})

    def test_08_partial_search(self):
        """Поиск по части имени без учёта регистра."""
        self.book.add("Алия Сапарова", "87011234567")
        self.book.add("Алибек", "87019876543")
        self.book.add("Дамир", "87017654321")
        self.assertEqual([name for name, _ in self.book.search("АЛИ")], ["Алибек", "Алия Сапарова"])
        self.assertEqual(self.book.search("Зарина"), [])

    def test_09_json_save_and_load(self):
        """Дополнительная функция: сохранение в JSON и загрузка обратно."""
        self.book.add("Алия", "87011234567")
        self.book.add("Дамир", "+77017654321")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "contacts.json")
            self.assertEqual(self.book.save(path), 2)
            restored = PhoneBook()
            self.assertEqual(restored.load(path), (2, 0))
            self.assertEqual(restored.contacts, self.book.contacts)

    def test_10_json_broken_file(self):
        """Повреждённый файл и неверные записи не ломают программу."""
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "contacts.json")
            with open(path, "w", encoding="utf-8") as file:
                file.write("{ это не JSON")
            with self.assertRaises(PhoneBookError):
                self.book.load(path)

            with open(path, "w", encoding="utf-8") as file:
                json.dump({"Алия": "87011234567", "Плохой": "123"}, file, ensure_ascii=False)
            self.assertEqual(self.book.load(path), (1, 1))

    def test_11_name_normalization(self):
        self.assertEqual(normalize_name("  алия   сапарова "), "Алия Сапарова")


if __name__ == "__main__":
    unittest.main(verbosity=2)
