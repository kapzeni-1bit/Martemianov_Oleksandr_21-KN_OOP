"""Задача 4.7 — плейлист."""


class Playlist:
    def __init__(self, songs=(), name="Playlist"):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Назва плейлиста має бути непорожнім рядком")
        if isinstance(songs, str):
            raise ValueError("Пісні мають бути послідовністю рядків, а не рядком")
        try:
            items = list(songs)
        except TypeError:
            raise ValueError("Пісні мають бути ітерабельними")
        for s in items:
            if not isinstance(s, str) or not s.strip():
                raise ValueError(f"Назва пісні має бути непорожнім рядком: {s!r}")
        self.name = name
        self._songs = items

    def __str__(self):
        return f"{self.name}: " + ", ".join(self._songs)

    def __repr__(self):
        return f"Playlist({self._songs!r}, name={self.name!r})"

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, idx):
        if isinstance(idx, slice):
            return Playlist(self._songs[idx], name=self.name)
        return self._songs[idx]

    def __contains__(self, song):
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)

    def __bool__(self):
        return len(self._songs) > 0

    def __add__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        return Playlist(self._songs + other._songs, name=self.name)

    def __iadd__(self, song):
        if not isinstance(song, str):
            return NotImplemented
        if not song.strip():
            raise ValueError("Назва пісні не може бути порожньою")
        self._songs.append(song)
        return self

    def __eq__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        return self._songs == other._songs

    __hash__ = None


if __name__ == "__main__":
    p = Playlist(["A", "B"], name="Mix")
    p += "C"
    q = p + Playlist(["D"])
    print(p, len(p), p[0], p[1:], "B" in p, bool(Playlist()), list(q))
    print(repr(p))
