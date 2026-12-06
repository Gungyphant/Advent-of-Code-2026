import itertools

from utils import *


def get_lambdas(buttons) -> list[Callable[int, int]]:
    """Convert buttons to their effects"""
    return [
        (lambda x, button=button: int(oct(x)[2:])) if button == "oct" else
        (lambda x, button=button: int("0" + str(x)[:-1])) if button == "bksp" else
        (lambda x, button=button: x * int(button[1:])) if button[0] == "*" else
        (lambda x, button=button: x // int(button[1:])) if button[0] == "/" else
        (lambda x, button=button: int(
            str(x).replace(button.split("->")[0], button.split("->")[1]))) if "->" in button else
        (lambda x, button=button: 10 * x + int(button))
        for button in (b[1:-1] for b in buttons)  # remove []
    ]


def part_one(provided_input: str) -> object:
    """Three times, apply every button to every number made so far"""
    button_lambdas = get_lambdas(provided_input.split())
    possible_numbers = {0}
    for iteration in range(3):
        new_possible_numbers = set()
        for button in button_lambdas:
            for current_number in possible_numbers:
                new_possible_numbers.add(button(current_number))
        possible_numbers.update(new_possible_numbers)
    return sum(possible_numbers)


def part_two(provided_input: str) -> object:
    """BFS on the numbers, ignoring 5+-digit numbers"""
    button_lambdas = get_lambdas(provided_input.split())
    checked_numbers = set()
    unchecked_numbers = {0}
    while unchecked_numbers:
        new_numbers = set()
        for num in unchecked_numbers:
            for button in button_lambdas:
                num_after_pressing = button(num)
                if num_after_pressing <= 9999 and num_after_pressing not in unchecked_numbers and num_after_pressing not in checked_numbers:
                    new_numbers.add(num_after_pressing)
        checked_numbers.update(unchecked_numbers)
        unchecked_numbers = new_numbers
    return sum(checked_numbers)


if __name__ == "__main__":
    with open("input 5.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
