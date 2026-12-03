from utils import *


def part_one(provided_input: str) -> object:
    grid = Grid(provided_input, lambda x: x == "#")
    width, height = grid.width, grid.height
    result = 0
    for square_size in range(1, min(width, height)):
        for left_x in range(width - square_size):
            right_x = left_x + square_size
            for top_y in range(height - square_size):
                bottom_y = top_y + square_size
                if grid[top_y][left_x] and grid[top_y][right_x] and grid[bottom_y][left_x] and grid[bottom_y][right_x]:
                    result += 1
    return result


def part_two(provided_input: str) -> object:
    pass


if __name__ == "__main__":
    print(part_one("""#..#
.##.
.##.
#..#"""))
    with open("input 3.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
