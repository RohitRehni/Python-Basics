"""
Topic: dunder_methods | Concept: classes | Stage: 02-intermediate
Run:   python3 02-intermediate/classes/dunder_methods.py

Explore:
* __repr__ (for developers) vs __str__ (for users)
* __eq__ and __hash__: equal objects must hash the same
* Operators: __add__, __mul__, __lt__ (functools.total_ordering fills the rest)
* Containers: __len__, __getitem__, __contains__, __iter__
* __bool__ for truthiness, __call__ to make instances callable
"""

from functools import total_ordering


@total_ordering
class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __str__(self) -> str:
        return f"<{self.x}, {self.y}>"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __lt__(self, other: "Vector") -> bool:
        return abs(self) < abs(other)

    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, k: float) -> "Vector":
        return Vector(self.x * k, self.y * k)

    def __abs__(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5

    def __bool__(self) -> bool:
        return bool(self.x or self.y)


class Playlist:
    def __init__(self, *songs: str) -> None:
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]  # also makes the object iterable and sliceable

    def __contains__(self, song: str) -> bool:
        return song in self._songs

    def __call__(self) -> str:
        return f"playing {self._songs[0]}"


def main() -> None:
    print("Topic: dunder methods")

    a, b = Vector(1, 2), Vector(3, 4)
    print(f"repr: {a!r}, str: {a}")
    print(f"a + b = {a + b}, a * 3 = {a * 3}, abs(b) = {abs(b)}")
    print(f"a == Vector(1, 2): {a == Vector(1, 2)}, a < b: {a < b}, a >= b: {a >= b}")
    print(f"set dedupes equal vectors: {len({a, Vector(1, 2)})}")
    print(f"bool(Vector(0, 0)) = {bool(Vector(0, 0))}")

    p = Playlist("intro", "song", "outro")
    print(f"len = {len(p)}, p[1] = {p[1]}, p[-2:] = {p[-2:]}, 'song' in p: {'song' in p}")
    print(f"iterate: {[s.upper() for s in p]}, call: {p()}")


if __name__ == "__main__":
    main()
