"""ЛР №13, вариант 17 (повышенный уровень).

История браузера на двух стеках:
  back_stack    — страницы, на которые можно вернуться «Назад»;
  forward_stack — страницы, куда можно пойти «Вперёд» после возврата.
Переход по новому адресу очищает стек «Вперёд» — так работает любой браузер.
Дополнительная функция: статистика просмотров и топ-3 страниц (Counter).
"""
from collections import Counter


class BrowserError(Exception):
    """Ошибка операции. Текст ошибки показывается пользователю."""


def normalize_url(url):
    """Проверяет адрес и приводит его к виду https://site.kz/путь."""
    url = url.strip()
    if not url:
        raise BrowserError("Адрес не может быть пустым.")
    if " " in url:
        raise BrowserError("В адресе не должно быть пробелов.")
    if "://" not in url:
        url = "https://" + url
    scheme, _, rest = url.partition("://")
    scheme = scheme.lower()
    if scheme not in ("http", "https"):
        raise BrowserError("Поддерживаются только адреса http:// и https://.")

    host, slash, path = rest.partition("/")
    host = host.lower()
    if "." not in host or host.startswith(".") or host.endswith(".") or ".." in host:
        raise BrowserError("Некорректный адрес сайта: нужен домен вида site.kz.")
    path = path.rstrip("/")
    return f"{scheme}://{host}" + (f"/{path}" if path else "")


class BrowserHistory:
    def __init__(self):
        self.back_stack = []  # стек «Назад»: вершина — последний элемент списка
        self.forward_stack = []  # стек «Вперёд»
        self.current = None  # открытая сейчас страница
        self.views = Counter()  # адрес -> сколько раз страница открывалась

    def visit(self, url):
        """Переход по адресу. Возвращает, сколько страниц удалено из «Вперёд»."""
        url = normalize_url(url)
        if url == self.current:
            raise BrowserError("Эта страница уже открыта — история не изменилась.")
        if self.current is not None:
            self.back_stack.append(self.current)  # push — O(1)
        cleared = len(self.forward_stack)
        self.forward_stack.clear()  # новый переход обрывает ветку «Вперёд»
        self.current = url
        self.views[url] += 1
        return cleared

    def back(self, steps=1):
        """Назад на steps страниц."""
        self._move(self.back_stack, self.forward_stack, steps, "назад")
        return self.current

    def forward(self, steps=1):
        """Вперёд на steps страниц."""
        self._move(self.forward_stack, self.back_stack, steps, "вперёд")
        return self.current

    def _move(self, source, target, steps, direction):
        """Перекладывает страницы между стеками. При ошибке ничего не меняет."""
        if not isinstance(steps, int) or steps < 1:
            raise BrowserError("Количество шагов — целое число не меньше 1.")
        if not source:
            raise BrowserError(f"Идти {direction} некуда: стек пуст.")
        if steps > len(source):
            raise BrowserError(f"Можно перейти {direction} максимум на {len(source)} стр.")
        for _ in range(steps):
            target.append(self.current)  # текущая страница уходит в другой стек
            self.current = source.pop()  # pop — O(1), берём вершину стека
        self.views[self.current] += 1

    def can_back(self):
        return len(self.back_stack)

    def can_forward(self):
        return len(self.forward_stack)

    def top_pages(self, count=3):
        """Самые просматриваемые страницы (дополнительная функция)."""
        return self.views.most_common(count)


# ---------- Меню ----------

MENU = """
===== Открыто: {current} | назад: {back} | вперёд: {forward} =====
1-Перейти по адресу  2-Назад  3-Вперёд  4-Оба стека  5-Топ-3  0-Выход"""


def ask_steps(prompt):
    answer = input(prompt).strip()
    if not answer:
        return 1
    if not answer.isdigit():
        raise BrowserError("Введите целое число шагов.")
    return int(answer)


def print_stack(title, stack):
    print(title)
    if not stack:
        print("   (пусто)")
    for number, url in enumerate(reversed(stack), start=1):  # сверху — вершина стека
        marker = "  <- вершина" if number == 1 else ""
        print(f"   {number}. {url}{marker}")


def main():
    browser = BrowserHistory()

    while True:
        print(MENU.format(
            current=browser.current or "(пустая вкладка)",
            back=browser.can_back(),
            forward=browser.can_forward(),
        ))
        try:
            choice = input("Выберите пункт: ").strip()

            if choice == "1":
                cleared = browser.visit(input("Адрес: "))
                print(f"Открыта страница {browser.current}")
                if cleared:
                    print(f"Стек «Вперёд» очищен (удалено страниц: {cleared}).")

            elif choice == "2":
                browser.back(ask_steps("Сколько шагов назад? [1]: "))
                print(f"Назад -> {browser.current}")

            elif choice == "3":
                browser.forward(ask_steps("Сколько шагов вперёд? [1]: "))
                print(f"Вперёд -> {browser.current}")

            elif choice == "4":
                print_stack("Стек «Назад»:", browser.back_stack)
                print(f"Текущая: {browser.current or '(нет)'}")
                print_stack("Стек «Вперёд»:", browser.forward_stack)

            elif choice == "5":
                top = browser.top_pages()
                if not top:
                    print("Пока нет просмотров.")
                for place, (url, count) in enumerate(top, start=1):
                    print(f"   {place}. {url} — просмотров: {count}")

            elif choice == "0":
                print("До свидания!")
                break

            else:
                print("Нет такого пункта. Введите число от 0 до 5.")

        except BrowserError as error:
            print(f"Ошибка: {error}")
        except (KeyboardInterrupt, EOFError):
            print("\nВыход из программы.")
            break


if __name__ == "__main__":
    main()
