"""ЛР №14, вариант 9 (средний уровень): оценка студента.

Контракт функции grade(score):
  вход   — баллы score: целое число от 0 до 100
           или строка с целым числом, как её возвращает input() (" 95 ");
  выход  — буква: 90–100 -> "A", 75–89 -> "B", 50–74 -> "C", 0–49 -> "F";
  ошибка — ValueError для баллов вне 0–100, дробных чисел, None, True/False,
           пустой строки и строки, в которой не целое число.
"""


def grade(score):
    """Возвращает буквенную оценку: 90–100 A, 75–89 B, 50–74 C, ниже 50 F."""
    # Творческое задание: строку из input() переводим в число сами
    if isinstance(score, str):
        text = score.strip()
        if not text.isdigit():
            raise ValueError("В строке должно быть целое неотрицательное число баллов")
        score = int(text)
    if isinstance(score, bool) or not isinstance(score, int):
        raise ValueError("Баллы должны быть целым числом")
    if not 0 <= score <= 100:
        raise ValueError("Баллы должны быть от 0 до 100")
    # исправлено: нестрогое сравнение «>=», нижняя граница входит в категорию
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"
