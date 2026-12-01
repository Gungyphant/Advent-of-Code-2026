def part_one(provided_input: str) -> object:
    """Take a Counter of the input to find the 3 most common, then multiply them together"""
    from math import prod
    from collections import Counter
    split_input = problem_input.splitlines()
    input_counts = Counter(split_input)
    sorted_by_count = sorted(input_counts.items(), key=lambda x: x[1], reverse=True)
    return prod(map(lambda x: int(x[0]), sorted_by_count[:3]))


def part_two(provided_input: str) -> object:
    """The same as Part One, but sorting in descending order rather than ascending order"""
    from math import prod
    from collections import Counter
    split_input = problem_input.splitlines()
    input_counts = Counter(split_input)
    sorted_by_count = sorted(input_counts.items(), key=lambda x: x[1])
    return prod(map(lambda x: int(x[0]), sorted_by_count[:3]))


if __name__ == "__main__":
    with open("input 1.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
