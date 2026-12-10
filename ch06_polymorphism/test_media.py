import pytest
from ch06_polymorphism.media import Song, Podcast, Video, MediaQueue


def make_queue():
    q = MediaQueue()
    q.add(Song("S", 200, "A"))
    q.add(Podcast("P", 1800, 3))
    q.add(Video("V", 100))
    return q


def test_total_duration():
    assert make_queue().total_duration() == 2100


def test_play_all():
    assert make_queue().play_all() == ["Пісня: S — A", "Подкаст: P (випуск 3)",
                                       "Відео: V [1080p]"]


def test_empty_queue():
    q = MediaQueue()
    assert q.total_duration() == 0
    assert q.play_all() == []
    assert len(q) == 0


def test_invalid():
    with pytest.raises(ValueError):
        Song("x", -1)
    with pytest.raises(TypeError):
        MediaQueue().add("not media")
