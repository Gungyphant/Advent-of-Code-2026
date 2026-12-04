from utils import *


def part_one(provided_input: str) -> object:
    """Consider every square position and size, and see if it exists"""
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
    """Like part_one, but instead of square size there's a primary_square_delta (distance parallel to the unrotated
    side), and a seconary_square_delta (distance perpendicular to the unrotated side)
    """
    grid = Grid(provided_input, lambda x: x == "#")
    width, height = grid.width, grid.height
    result = 0
    for primary_square_delta in range(1, min(width, height)):  # along
        for secondary_square_delta in range(0, min(width, height)):  # down
            # if primary_square_delta == secondary_square_delta == 0: continue
            # e.g. psd = 3, ssd = 1:
            #  01234
            # 0 #
            # 1    #
            # 2
            # 3#
            # 4   #
            for leftmost_x in range(width - primary_square_delta - secondary_square_delta):
                top_left_x = leftmost_x + secondary_square_delta
                bottom_left_x = leftmost_x
                top_right_x = top_left_x + primary_square_delta
                bottom_right_x = bottom_left_x + primary_square_delta
                for uppermost_y in range(height - secondary_square_delta - primary_square_delta):
                    top_left_y = uppermost_y
                    bottom_left_y = top_left_y + primary_square_delta
                    top_right_y = top_left_y + secondary_square_delta
                    bottom_right_y = bottom_left_y + secondary_square_delta
                    if grid[top_left_y][top_left_x] and grid[top_right_y][top_right_x] and grid[bottom_left_y][bottom_left_x] and grid[bottom_right_y][bottom_right_x]:
                        result += 1
    return result



if __name__ == "__main__":
#     print(part_two("""#..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#"""))
#     print(part_two("""..#....
# ....#..
# .#....#
# ...#...
# #....#.
# ..#....
# ....#.."""))
    with open("input 3.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
