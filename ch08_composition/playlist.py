"""Задача 8.10: Playlist і копіювання."""
import copy


class Song:
    def __init__(self, title):
        if not isinstance(title, str) or not title:
            raise ValueError("title must be a non-empty string")
        self.title = title

    def __repr__(self):
        return f"Song({self.title!r})"


class Playlist:
    """Плейлист. Зв'язок: АГРЕГАЦІЯ — пісні передаються ззовні.
    shallow_copy ділить ті самі Song, deep_copy створює незалежні."""

    def __init__(self, name="playlist"):
        self.name = name
        self._songs = []

    @property
    def songs(self):
        return tuple(self._songs)

    def add(self, song):
        if not isinstance(song, Song):
            raise TypeError("song must be a Song")
        self._songs.append(song)

    def shallow_copy(self):
        return copy.copy(self)._with_list(list(self._songs))

    def deep_copy(self):
        return copy.deepcopy(self)

    def _with_list(self, songs):
        self._songs = songs
        return self


if __name__ == "__main__":
    p = Playlist()
    p.add(Song("A"))
    sh, dp = p.shallow_copy(), p.deep_copy()
    sh.songs[0].title = "changed"
    print(p.songs, dp.songs)
