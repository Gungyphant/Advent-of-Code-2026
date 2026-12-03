from typing import Callable


class Grid[T]:
    width: int
    height: int
    values: list[list[T]]

    def __init__(self, values_as_str: str, converter: Callable[[str], T] | None = None):
        lines = values_as_str.splitlines()
        self.height = len(lines)
        self.width = len(lines[0])
        if converter is None:
            self.values = [list(l) for l in lines]
        else:
            self.values = [list(map(converter, l)) for l in lines]

    def __getitem__(self, item: int) -> list[T]:
        return self.values[item]
