"""Задача 6.7: медіа-контент і черга відтворення."""
from abc import ABC, abstractmethod


class Media(ABC):
    """Медіа з назвою та тривалістю в секундах."""

    def __init__(self, title: str, seconds: int):
        if seconds < 0:
            raise ValueError("Тривалість не може бути від'ємною")
        self.title = title
        self._seconds = seconds

    def duration(self) -> int:
        """Тривалість у секундах."""
        return self._seconds

    @abstractmethod
    def play(self) -> str:
        """Рядок, що описує відтворення."""


class Song(Media):
    """Пісня."""

    def __init__(self, title, seconds, artist="Невідомий"):
        super().__init__(title, seconds)
        self.artist = artist

    def play(self):
        return f"Пісня: {self.title} — {self.artist}"


class Podcast(Media):
    """Подкаст."""

    def __init__(self, title, seconds, episode=1):
        super().__init__(title, seconds)
        self.episode = episode

    def play(self):
        return f"Подкаст: {self.title} (випуск {self.episode})"


class Video(Media):
    """Відео."""

    def __init__(self, title, seconds, resolution="1080p"):
        super().__init__(title, seconds)
        self.resolution = resolution

    def play(self):
        return f"Відео: {self.title} [{self.resolution}]"


class MediaQueue:
    """Черга медіа."""

    def __init__(self):
        self._items = []

    def add(self, media: Media) -> None:
        """Додає медіа; об'єкт без play/duration відхиляється."""
        if not (callable(getattr(media, "play", None))
                and callable(getattr(media, "duration", None))):
            raise TypeError("Об'єкт не є медіа")
        self._items.append(media)

    def total_duration(self) -> int:
        """Загальна тривалість черги в секундах."""
        return sum(m.duration() for m in self._items)

    def play_all(self) -> list:
        """Відтворює все по черзі, повертає список рядків."""
        return [m.play() for m in self._items]

    def __len__(self):
        return len(self._items)


if __name__ == "__main__":
    q = MediaQueue()
    for m in (Song("Intro", 200, "Band"), Podcast("Tech", 1800, 5), Video("Clip", 90)):
        q.add(m)
    print(q.play_all())
    print("Разом, с:", q.total_duration())
