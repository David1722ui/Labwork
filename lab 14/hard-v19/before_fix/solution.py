"""ЛР №14, вариант 19 (повышенный уровень): бронирование мест.

ВЕРСИЯ ДО ИСПРАВЛЕНИЯ: в ней специально оставлен дефект и точка останова,
чтобы воспроизвести FAIL в тестах и посмотреть переменные в отладчике pdb.
Исправленная версия лежит на уровень выше: ../solution.py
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
        breakpoint()  # временная точка останова для отладки
        if not 0 <= seat <= self.size:  # ДЕФЕКТ: места нумеруются с 1, а проверка пропускает 0
            raise ValueError(f"Места {seat} нет: номера от 1 до {self.size}")

    def book(self, seat):
        """Бронирует место. Занятое место повторно не бронируется."""
        self._check_seat(seat)
        if seat in self.booked:
            raise ValueError(f"Место {seat} уже забронировано")
        self.booked.add(seat)

    def is_booked(self, seat):
        """True, если место занято."""
        self._check_seat(seat)
        return seat in self.booked

    def free_seats(self):
        """Список свободных мест по возрастанию."""
        return [seat for seat in range(1, self.size + 1) if seat not in self.booked]
