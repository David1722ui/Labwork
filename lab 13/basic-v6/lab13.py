"""ЛР №13, вариант 6 (базовый уровень).

Телефонная книга: словарь «имя -> телефон».
Операции: добавление, поиск, изменение и удаление контакта, просмотр всех.
Дополнительная функция: сохранение и загрузка контактов в файл JSON.
"""
import json
import os

# Файл с контактами лежит рядом с программой.
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contacts.json")
MIN_DIGITS = 10  # минимальное количество цифр в номере
MAX_DIGITS = 15  # максимальное количество цифр в номере (международный стандарт)


class PhoneBookError(Exception):
    """Ошибка операции. Текст ошибки показывается пользователю."""


def normalize_name(name):
    """Убирает лишние пробелы и приводит имя к виду «Алия Сапарова».

    Благодаря этому «алия» и «  АЛИЯ » считаются одним и тем же ключом словаря.
    """
    cleaned = " ".join(name.split())
    if not cleaned:
        raise PhoneBookError("Имя не может быть пустым.")
    return cleaned.title()


def normalize_phone(phone):
    """Проверяет номер и оставляет в нём только «+» в начале и цифры."""
    phone = phone.strip()
    if not phone:
        raise PhoneBookError("Телефон не может быть пустым.")
    allowed = set("+0123456789 -()")
    if any(char not in allowed for char in phone):
        raise PhoneBookError("Телефон может содержать только цифры, пробелы, «+», «-» и скобки.")
    if "+" in phone[1:]:
        raise PhoneBookError("Знак «+» допускается только в начале номера.")
    digits = "".join(char for char in phone if char.isdigit())
    if not MIN_DIGITS <= len(digits) <= MAX_DIGITS:
        raise PhoneBookError(
            f"В номере должно быть от {MIN_DIGITS} до {MAX_DIGITS} цифр, а сейчас {len(digits)}."
        )
    return ("+" if phone.startswith("+") else "") + digits


class PhoneBook:
    """Телефонная книга на словаре: ключ — имя, значение — телефон."""

    def __init__(self):
        self.contacts = {}
        self.changed = False  # есть ли несохранённые изменения

    def add(self, name, phone):
        """Добавляет новый контакт. Повторное имя не допускается."""
        name = normalize_name(name)
        if name in self.contacts:  # проверка ключа в словаре — O(1)
            raise PhoneBookError(f"Контакт «{name}» уже есть. Чтобы сменить номер, выберите «Изменить».")
        self.contacts[name] = normalize_phone(phone)
        self.changed = True
        return name

    def find(self, name):
        """Ищет контакт по точному имени. Возвращает пару (имя, телефон)."""
        name = normalize_name(name)
        phone = self.contacts.get(name)  # get() не вызывает KeyError
        if phone is None:
            raise PhoneBookError(f"Контакт «{name}» не найден.")
        return name, phone

    def search(self, part):
        """Ищет контакты, в имени которых есть часть строки (без учёта регистра)."""
        part = " ".join(part.split()).casefold()
        if not part:
            return []
        return sorted((name, phone) for name, phone in self.contacts.items() if part in name.casefold())

    def update(self, name, new_phone):
        """Меняет телефон существующего контакта."""
        name, _ = self.find(name)
        self.contacts[name] = normalize_phone(new_phone)
        self.changed = True
        return name

    def delete(self, name):
        """Удаляет контакт и возвращает его телефон."""
        name, _ = self.find(name)
        self.changed = True
        return name, self.contacts.pop(name)

    def all_contacts(self):
        """Все контакты по алфавиту."""
        return sorted(self.contacts.items())

    # ---------- Дополнительная функция: JSON ----------

    def save(self, path=None):
        """Сохраняет словарь в JSON. Словарь Python напрямую соответствует объекту JSON."""
        path = path or DATA_FILE
        with open(path, "w", encoding="utf-8") as file:
            json.dump(self.contacts, file, ensure_ascii=False, indent=2, sort_keys=True)
        self.changed = False
        return len(self.contacts)

    def load(self, path=None):
        """Загружает контакты из JSON. Неверные записи пропускает.

        Возвращает пару (загружено, пропущено).
        """
        path = path or DATA_FILE
        if not os.path.exists(path):
            return 0, 0
        try:
            with open(path, encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, json.JSONDecodeError):
            raise PhoneBookError(f"Файл {os.path.basename(path)} повреждён — начинаем с пустой книги.")
        if not isinstance(data, dict):
            raise PhoneBookError(f"В файле {os.path.basename(path)} неверный формат — начинаем с пустой книги.")

        loaded, skipped = {}, 0
        for name, phone in data.items():
            try:
                loaded[normalize_name(str(name))] = normalize_phone(str(phone))
            except PhoneBookError:
                skipped += 1
        self.contacts = loaded
        self.changed = False
        return len(loaded), skipped


# ---------- Меню ----------

MENU = """
===== Телефонная книга (контактов: {count}) =====
1-Все контакты  2-Добавить  3-Найти  4-Изменить  5-Удалить  6-Сохранить  0-Выход"""


def print_contacts(contacts):
    for number, (name, phone) in enumerate(contacts, start=1):
        print(f"{number:>3}. {name:<22} {phone}")


def main():
    book = PhoneBook()
    try:
        loaded, skipped = book.load()
        if loaded:
            print(f"Загружено контактов из файла: {loaded}")
        if skipped:
            print(f"Пропущено неверных записей: {skipped}")
    except PhoneBookError as error:
        print(error)

    while True:
        print(MENU.format(count=len(book.contacts)))
        try:
            choice = input("Выберите пункт: ").strip()

            if choice == "1":
                contacts = book.all_contacts()
                if contacts:
                    print(f"Контактов: {len(contacts)}")
                    print_contacts(contacts)
                else:
                    print("Телефонная книга пуста.")

            elif choice == "2":
                name = book.add(input("Имя: "), input("Телефон: "))
                print(f"Контакт «{name}» добавлен.")

            elif choice == "3":
                query = input("Имя для поиска: ")
                try:
                    name, phone = book.find(query)
                    print(f"{name}: {phone}")
                except PhoneBookError as error:
                    print(f"Ошибка: {error}")
                    similar = book.search(query)
                    if similar:
                        print("Похожие контакты:")
                        print_contacts(similar)

            elif choice == "4":
                name = book.update(input("Имя: "), input("Новый телефон: "))
                print(f"Телефон контакта «{name}» изменён.")

            elif choice == "5":
                name, phone = book.delete(input("Имя: "))
                print(f"Контакт «{name}» ({phone}) удалён.")

            elif choice == "6":
                count = book.save()
                print(f"Сохранено контактов: {count} (файл {os.path.basename(DATA_FILE)}).")

            elif choice == "0":
                if book.changed and input("Сохранить изменения перед выходом? (д/н): ").strip().lower() in ("д", "да", "y"):
                    print(f"Сохранено контактов: {book.save()}.")
                print("До свидания!")
                break

            else:
                print("Нет такого пункта. Введите число от 0 до 6.")

        except PhoneBookError as error:
            print(f"Ошибка: {error}")
        except (KeyboardInterrupt, EOFError):
            print("\nВыход из программы.")
            break


if __name__ == "__main__":
    main()
