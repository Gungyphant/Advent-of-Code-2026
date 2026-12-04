from utils import *


def part_one(provided_input: str) -> object:
    result = 0
    for barcode in provided_input.splitlines():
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
                result += length
                break
    return result


def part_two(provided_input: str) -> object:
    pass


if __name__ == "__main__":
    print(part_one("""rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""))
    with open("input 4.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
