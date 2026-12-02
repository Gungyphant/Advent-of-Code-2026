from functools import cache

ORDER = "roygbv"


@cache
def calculate_distance(start_colour, end_colour) -> int:
    return (ORDER.index(end_colour) - ORDER.index(start_colour) - 1) % len(ORDER) + 1


def part_one(provided_input: str) -> object:
    """For each pair of colours visited, calculate the distance travelled"""
    provided_input = provided_input.replace("\n", "")
    colour_path = "r" + provided_input
    result = 0
    for current_colour, next_colour in zip(colour_path, colour_path[1:]):
        result += calculate_distance(current_colour, next_colour)
    return result


def part_two(provided_input: str) -> object:
    """Sort the input into rr...rvv...vbb...bgg...gyy...yoo...o"""
    provided_input = provided_input.replace("\n", "")
    return part_one("".join(sorted(provided_input, key=lambda x: 0 if x == "r" else 6 - ORDER.index(x))))


if __name__ == "__main__":
    with open("input 2.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
