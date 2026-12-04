"""ЛР №14, вариант 6 (базовый уровень): перевод секунд.

Контракт функции convert_seconds(total):
  вход   — количество секунд total: целое число >= 0 (True/False не считаются числом);
  выход  — кортеж (часы, минуты, секунды): минуты и секунды от 0 до 59,
           часы не ограничены (90061 -> (25, 1, 1));
  ошибка — ValueError для отрицательного числа, дробного числа, строки, None, True/False.
"""


def convert_seconds(total):
    """Переводит неотрицательное целое число секунд в кортеж (часы, минуты, секунды)."""
    # Творческое задание: в Python True/False — это тоже int (True == 1), отсекаем их отдельно
    if isinstance(total, bool):
        raise ValueError("True/False не являются количеством секунд")
    if not isinstance(total, int):
        raise ValueError("Количество секунд должно быть целым числом")
    if total < 0:
        raise ValueError("Количество секунд не может быть отрицательным")
    hours = total // 3600
    minutes = total % 3600 // 60  # исправлено: сначала убираем полные часы, потом делим на 60
    seconds = total % 60
    return hours, minutes, seconds
