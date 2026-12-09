from functools import cache

from utils import *


def parse_input(input: str) -> tuple[str, int, int]:
    seed, s_start, s_length = map(lambda x: x.split(": ")[1], input.splitlines())
    return seed, int(s_start), int(s_length)


def part_one(provided_input: str) -> object:
    """Repeatedly add the specific bit of text, reversed, to the end of the password until it's long enough, then get
    the part we want
    """
    seed, password_start, password_length = parse_input(provided_input)
    full_text = seed
    copy_start = 0
    copy_end = 1  # exclusive
    while len(full_text) < password_start + password_length:
        full_text += full_text[copy_start:copy_end][::-1]
        copy_start += 1
        copy_end += 2
    return full_text[password_start - 1:password_start + password_length - 1]


def round(num) -> int:
    """Like builtins.round, except .5 rounds up"""
    integer, fraction = divmod(num, 1)
    if fraction >= 0.5:
        return int(integer + 1)
    else:
        return int(integer)


@cache
def get_char_at_position(seed: str, char_index: int) -> str:
    """Recursively get the letter it copied from"""
    from math import sqrt
    if char_index < len(seed):
        return seed[char_index]
    # Let the seed be the letters a1, a2, ... ak
    # After the first k letters, we have a region of length 1, then a region of length 2, then a region of length 3, ...
    # Hence, the region of the ith character can be found by r = round(sqrt(0.25 + 2(i - k))) (https://www.desmos.com/calculator/4hije2zc7n)
    region = round(sqrt(0.25 + 2 * (char_index - len(seed))))
    index_in_region = (char_index - len(seed)) - region * (region - 1) // 2
    # Region r is the letters from (r - 1) to (2r - 1) (excl), reversed
    copied_from_index = 2 * region - 2 - index_in_region
    return get_char_at_position(seed, copied_from_index)


def part_two(provided_input: str) -> object:
    """Use get_char_at_position on every letter of the password"""
    seed, password_start, password_length = parse_input(provided_input)
    password_start += 100_000_000_000_000
    return "".join(map(lambda x: get_char_at_position(seed, x), range(password_start - 1, password_start + password_length - 1)))


if __name__ == "__main__":
    print(part_two("""Seed: abcde
Password start: 60
Password length: 8"""))
    with open("input 8.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
