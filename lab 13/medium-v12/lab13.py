"""ЛР №13, вариант 12 (средний уровень).

Очередь задач техподдержки: приём заявок, обработка по принципу FIFO
(первой пришла — первой обработана), подсчёт выполненных заявок по категориям.
Дополнительная функция: журнал операций — последние 20 событий с временем.
"""
from collections import deque
from datetime import datetime

CATEGORIES = ("Сеть", "Оборудование", "Программы", "Доступ")
MAX_TEXT = 200  # максимальная длина описания заявки
LOG_SIZE = 20  # сколько последних событий хранит журнал


class SupportError(Exception):
    """Ошибка операции. Текст ошибки показывается пользователю."""


def now():
    return datetime.now().strftime("%H:%M:%S")


class SupportDesk:
    def __init__(self, clock=now):
        self.queue = deque()  # заявки в порядке поступления (FIFO)
        self.done_by_category = {category: 0 for category in CATEGORIES}  # категория -> выполнено
        self.log = deque(maxlen=LOG_SIZE)  # журнал: самые старые записи вытесняются сами
        self.next_id = 1
        self.clock = clock

    def _write_log(self, text):
        self.log.append(f"{self.clock()}  {text}")

    @staticmethod
    def resolve_category(value):
        """Категория по номеру («1») или по названию («сеть»)."""
        value = value.strip()
        if value.isdigit() and 1 <= int(value) <= len(CATEGORIES):
            return CATEGORIES[int(value) - 1]
        for category in CATEGORIES:
            if category.casefold() == value.casefold():
                return category
        options = ", ".join(f"{number} — {name}" for number, name in enumerate(CATEGORIES, start=1))
        raise SupportError(f"Нет такой категории. Доступны: {options}.")

    def add(self, text, category):
        """Принимает заявку и ставит её в конец очереди."""
        text = " ".join(text.split())
        if not text:
            raise SupportError("Описание заявки не может быть пустым.")
        if len(text) > MAX_TEXT:
            raise SupportError(f"Описание длиннее {MAX_TEXT} символов ({len(text)}).")
        category = self.resolve_category(category)

        # Одинаковая заявка, которая ещё ждёт в очереди, — дубликат.
        for ticket in self.queue:
            if ticket["category"] == category and ticket["text"].casefold() == text.casefold():
                raise SupportError(f"Такая заявка уже ждёт в очереди (№{ticket['id']}).")

        ticket = {"id": self.next_id, "text": text, "category": category}
        self.next_id += 1
        self.queue.append(ticket)  # в конец очереди — O(1)
        self._write_log(f"Принята заявка №{ticket['id']} ({category}): {text}")
        return ticket

    def process_next(self):
        """Обрабатывает первую заявку в очереди (FIFO)."""
        if not self.queue:
            raise SupportError("Очередь пуста — обрабатывать нечего.")
        ticket = self.queue.popleft()  # из начала очереди — O(1) благодаря deque
        self.done_by_category[ticket["category"]] += 1
        self._write_log(f"Обработана заявка №{ticket['id']} ({ticket['category']})")
        return ticket

    def waiting(self):
        """Заявки, ожидающие обработки, в порядке очереди."""
        return list(self.queue)

    def stats(self):
        """Выполненные заявки по категориям и общее число."""
        return dict(self.done_by_category), sum(self.done_by_category.values())

    def history(self):
        return list(self.log)


# ---------- Меню ----------

MENU = """
===== Техподдержка | в очереди: {waiting} | выполнено: {done} =====
1-Принять заявку  2-Обработать следующую  3-Очередь  4-Статистика  5-Журнал  0-Выход"""


def main():
    desk = SupportDesk()
    categories = "  ".join(f"{number} — {name}" for number, name in enumerate(CATEGORIES, start=1))

    while True:
        print(MENU.format(waiting=len(desk.queue), done=desk.stats()[1]))
        try:
            choice = input("Выберите пункт: ").strip()

            if choice == "1":
                text = input("Описание проблемы: ")
                print(f"Категории: {categories}")
                ticket = desk.add(text, input("Категория: "))
                print(f"Заявка №{ticket['id']} принята. Перед ней в очереди: {len(desk.queue) - 1}.")

            elif choice == "2":
                ticket = desk.process_next()
                print(f"Обработана заявка №{ticket['id']} [{ticket['category']}]: {ticket['text']}")
                print(f"Осталось в очереди: {len(desk.queue)}")

            elif choice == "3":
                tickets = desk.waiting()
                if not tickets:
                    print("Очередь пуста.")
                for place, ticket in enumerate(tickets, start=1):
                    print(f"{place:>3}. №{ticket['id']:<3} {ticket['category']:<13} {ticket['text']}")

            elif choice == "4":
                by_category, total = desk.stats()
                print("Выполнено по категориям:")
                for category, count in by_category.items():
                    print(f"   {category:<13} {count}")
                print(f"   {'Всего':<13} {total}")

            elif choice == "5":
                entries = desk.history()
                if not entries:
                    print("Журнал пуст.")
                else:
                    print(f"Последние события (хранится до {LOG_SIZE}):")
                    for entry in entries:
                        print("   " + entry)

            elif choice == "0":
                if desk.queue:
                    print(f"Внимание: в очереди осталось заявок: {len(desk.queue)}.")
                print("До свидания!")
                break

            else:
                print("Нет такого пункта. Введите число от 0 до 5.")

        except SupportError as error:
            print(f"Ошибка: {error}")
        except (KeyboardInterrupt, EOFError):
            print("\nВыход из программы.")
            break


if __name__ == "__main__":
    main()
