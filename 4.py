from utils import *


def solve_barcode(barcode: str) -> int:
    """Find the minimum number of instructions to generate barcode"""
    for length in range(1, len(barcode) + 1):
        instructions: list[str | None] = [None for _ in range(length)]
        for i, colour in enumerate(barcode):
            if colour == "?": continue
            instruction_i = i % length
            current_instruction = instructions[instruction_i]
            if current_instruction is not None and current_instruction != colour:
                # The colours don't match; this length is impossible
                break
            else:
                instructions[instruction_i] = colour
        else:
            # None failed; it's a valid length
            return length


def part_one(provided_input: str) -> object:
    """Use solve_barcode on every barcode and find the total"""
    result = 0
    for barcode in provided_input.splitlines():
        result += solve_barcode(barcode)
    return result


def part_two(provided_input: str) -> object:
    """Convert the input to one barcode and use solve_barcode on it"""
    return solve_barcode(provided_input.replace("\n", ""))


if __name__ == "__main__":
#     print(part_two("""rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r"""))
    with open("input 4.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
