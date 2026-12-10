"""Задача 12.3 — Controller (GRASP)."""


class TodoList:
    """Модель списку справ; нічого не знає про UI."""

    def __init__(self):
        """Створює порожній список."""
        self._items = []  # список [текст, виконано]

    def add(self, text):
        """Додає справу."""
        if not text.strip():
            raise ValueError("text must not be empty")
        self._items.append([text.strip(), False])

    def done(self, number):
        """Позначає справу з номером (з 1) виконаною."""
        if not 1 <= number <= len(self._items):
            raise ValueError(f"no item {number}")
        self._items[number - 1][1] = True

    def render(self):
        """Повертає список рядків для показу."""
        return [f"{i}. [{'x' if d else ' '}] {t}"
                for i, (t, d) in enumerate(self._items, 1)]


class TodoController:
    """Controller: приймає команди від UI і делегує їх моделі.

    Єдина точка входу між інтерфейсом та доменною логікою."""

    def __init__(self, model):
        """Зберігає модель, якою керує."""
        self._model = model

    def handle(self, command):
        """Виконує `add текст`, `done N` або `list`; повертає відповідь."""
        parts = command.strip().split(maxsplit=1)
        if not parts:
            return "error: empty command"
        name = parts[0]
        arg = parts[1] if len(parts) > 1 else ""
        try:
            if name == "add":
                self._model.add(arg)
                return "added"
            if name == "done":
                self._model.done(int(arg))
                return "done"
            if name == "list":
                return "\n".join(self._model.render()) or "empty"
        except ValueError as exc:
            return f"error: {exc}"
        return f"error: unknown command {name}"


def run_ui(controller, lines):
    """Тонкий UI: передає рядки контролеру, друкує і повертає відповіді."""
    answers = []
    for line in lines:
        answer = controller.handle(line)
        print(answer)
        answers.append(answer)
    return answers


if __name__ == "__main__":
    run_ui(TodoController(TodoList()), ["add молоко", "add хліб", "done 1", "list"])
