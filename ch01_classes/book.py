class Book:
    """Книга: назва, автор, кількість сторінок і поточна сторінка."""

    def __init__(self, title: str, author: str, pages: int) -> None:
        if pages <= 0:
            raise ValueError("Кількість сторінок має бути додатною")
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 0

    def read(self, n: int) -> None:
        """Прочитати n сторінок (не далі останньої)."""
        if n < 0:
            raise ValueError("n не може бути від'ємним")
        self.current_page = min(self.pages, self.current_page + n)

    def progress(self) -> float:
        """Відсоток прочитаного."""
        return self.current_page / self.pages * 100

    def is_finished(self) -> bool:
        """Чи прочитано книгу повністю."""
        return self.current_page >= self.pages


if __name__ == "__main__":
    b1 = Book("Кобзар", "Шевченко", 200)
    b2 = Book("Intermezzo", "Коцюбинський", 50)
    b1.read(50)
    b2.read(100)
    print(b1.progress(), b2.progress(), b2.is_finished())
