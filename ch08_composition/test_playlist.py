import pytest
from ch08_composition.playlist import Playlist, Song


def make():
    p = Playlist("p")
    p.add(Song("A"))
    p.add(Song("B"))
    return p


def test_shallow_copy_shares_songs():
    p = make()
    c = p.shallow_copy()
    c.songs[0].title = "changed"
    assert p.songs[0].title == "changed"


def test_deep_copy_independent():
    p = make()
    c = p.deep_copy()
    c.songs[0].title = "changed"
    assert p.songs[0].title == "A"


def test_shallow_copy_has_own_list():
    p = make()
    c = p.shallow_copy()
    c.add(Song("C"))
    assert len(p.songs) == 2 and len(c.songs) == 3


def test_empty_playlist_copies():
    p = Playlist()
    assert p.shallow_copy().songs == () and p.deep_copy().songs == ()


def test_invalid_song():
    with pytest.raises(TypeError):
        Playlist().add("A")
    with pytest.raises(ValueError):
        Song("")
