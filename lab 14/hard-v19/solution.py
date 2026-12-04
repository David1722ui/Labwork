"""ЛР №14, вариант 19 (повышенный уровень): бронирование мест.

Контракт класса Booking(size):
  size             — количество мест: целое число >= 1, места нумеруются от 1 до size;
  book(seat)       — бронирует место; номер вне 1..size, не целое число
                     или уже занятое место -> ValueError, состояние не меняется;
  is_booked(seat)  — True/False, неверный номер -> ValueError;
  free_seats()     — список свободных мест по возрастанию;
  book_many(seats) — творческое задание: бронирует несколько мест «всё или ничего»:
                     если хоть одно место неверное, занятое или повторяется,
                     ValueError и НИ ОДНО место не бронируется.
"""


class Booking:
    """Зал с местами, пронумерованными от 1 до size."""

    def __init__(self, size):
        if isinstance(size, bool) or not isinstance(size, int) or size < 1:
            raise ValueError("Количество мест должно быть целым числом не меньше 1")
        self.size = size
        self.booked = set()  # номера занятых мест

    def _check_seat(self, seat):
        """Проверяет номер места. Неверный номер -> ValueError."""
        if isinstance(seat, bool) or not isinstance(seat, int):
            raise ValueError("Номер места должен быть целым числом")
        if not 1 <= seat <= self.size:  # исправлено: места нумеруются с 1, а не с 0
            raise ValueError(f"Места {seat} нет: номера от 1 до {self.size}")

    def book(self, seat):
        """Бронирует место. Занятое место повторно не бронируется."""
        self._check_seat(seat)
        if seat in self.booked:
            raise ValueError(f"Место {seat} уже забронировано")
        self.booked.add(seat)

    def book_many(self, seats):
        """Бронирует несколько мест сразу: либо все, либо ни одного."""
        seats = list(seats)
        if not seats:
            raise ValueError("Не указано ни одного места")
        for seat in seats:  # 1) сначала только проверяем — ничего не меняя
            self._check_seat(seat)
        if len(set(seats)) != len(seats):
            raise ValueError("Одно и то же место указано дважды")
        taken = sorted(set(seats) & self.booked)
        if taken:
            raise ValueError(f"Уже заняты места: {', '.join(map(str, taken))}")
        self.booked.update(seats)  # 2) все проверки пройдены — бронируем всё разом

    def is_booked(self, seat):
        """True, если место занято."""
        self._check_seat(seat)
        return seat in self.booked

    def free_seats(self):
        """Список свободных мест по возрастанию."""
        return [seat for seat in range(1, self.size + 1) if seat not in self.booked]
