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


def part_two(provided_input: str) -> object:
    pass


if __name__ == "__main__":
#     print(part_one("""Seed: abcde
# Password start: 60
# Password length: 8"""))
    with open("input 8.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
