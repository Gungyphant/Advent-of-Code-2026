from collections import defaultdict

from utils import *


def parse_grid(provided_input) -> dict[str, set[str]]:
    """Converts input into a grid (an adjacency set)"""
    lights = defaultdict(set)
    for line in provided_input.splitlines():
        source, s_others = line.split("-")
        others = s_others.split(",")
        lights[source].update(others)
        for other in others:
            lights[other].add(source)
    return lights


def part_one(provided_input: str) -> object:
    """Find the corners, and then find the node that is furthest from the corners using BFS"""
    grid = parse_grid(provided_input)
    unexplored_nodes = {k for k, v in grid.items() if len(v) == 2}  # the corners
    explored_nodes = set()
    while unexplored_nodes:
        new_nodes = set()
        for node in unexplored_nodes:
            for neighbour in grid[node]:
                if neighbour not in unexplored_nodes and neighbour not in explored_nodes:
                    new_nodes.add(neighbour)
        explored_nodes.update(unexplored_nodes)
        unexplored_nodes = new_nodes
    return node


def part_two(provided_input: str, known_positions: tuple[tuple[int, int], tuple[int, int], tuple[int, int]] = ((47, 30), (29, 59), (56, 35))) -> object:
    """Use the factor that corner lights have exactly 2 neighbours and edge lights exactly 3 to construct a valid edge,
    and from there every pair of diagonally-adjacent nodes have 1 neighbour not already in the grid, allowing the entire
    grid to be constructed. From there, compare the difference in indices between one and two and the difference in
    position between one and two to flip and move the grid until they're in the right places (then verify with three),
    and then find the position of 2026 in the transformed grid.
    """
    from math import isqrt
    grid = parse_grid(provided_input)
    corner_nodes = [k for k, v in grid.items() if len(v) == 2]
    edge_nodes = [k for k, v in grid.items() if len(v) == 3]

    ## Create the grid
    grid_size = isqrt(len(grid))
    # noinspection bad-assignment
    layout: list[list[str | None]] = [[None for _ in range(grid_size)] for _ in range(grid_size)]
    # Assemble the border
    # Start with an arbitrary corner:
    current = layout[0][0] = corner_nodes[0]
    visited = [current]
    DIRECTIONS = (n for n in [(1, 0), (0, 1), (-1, 0), (0, -1)])
    position = (0, 0)
    direction = next(DIRECTIONS)
    while True:
        for neighbour in grid[current]:
            if neighbour in visited: continue
            if neighbour in edge_nodes or neighbour in corner_nodes:
                current = neighbour
                position = (position[0] + direction[0], position[1] + direction[1])
                visited.append(neighbour)
                layout[position[1]][position[0]] = current
                if neighbour in corner_nodes:
                    direction = next(DIRECTIONS)
                break
        else:
            # None found
            break
    # Put in every other cell
    placed_cells = set(corner_nodes + edge_nodes)
    for y in range(1, grid_size - 1):
        for x in range(1, grid_size - 1):
            # noinspection bad-assignment
            above_neighbour: str = layout[y - 1][x]
            # noinspection bad-assignment
            left_neighbour: str = layout[y][x - 1]
            this_cell = next(n for n in grid[above_neighbour].intersection(grid[left_neighbour]) if n not in placed_cells)
            placed_cells.add(this_cell)
            layout[y][x] = this_cell

    ## Align the layout correctly
    one_position, two_position, three_position = known_positions
    one_indices, two_indices, three_indices = [
        sum(
            (
                [
                    (x, y)
                    for x, val in enumerate(line)
                    if val == num
                ]
                for y, line in enumerate(layout)),
            []
        )[0]
        for num in "123"
    ]
    # Instead of actually altering the layout, make a lambda that transforms from indices to position
    indices_to_position_transform = lambda x: x
    # Rotate the layout as necessary
    one_to_two_position_offset = (two_position[0] - one_position[0], two_position[1] - one_position[1])
    one_to_two_indices_offset = (two_indices[0] - one_indices[0], two_indices[1] - one_indices[1])
    if abs(one_to_two_position_offset[1]) == abs(one_to_two_indices_offset[0]):
        # Swap the axes
        indices_to_position_transform = lambda x, indices_to_position_transform=indices_to_position_transform: (indices_to_position_transform(x)[1], indices_to_position_transform(x)[0])
        one_to_two_indices_offset = (one_to_two_indices_offset[1], one_to_two_indices_offset[0])
    if one_to_two_indices_offset[0] == -one_to_two_position_offset[0]:
        # Flip x
        indices_to_position_transform = lambda x, indices_to_position_transform=indices_to_position_transform: (-indices_to_position_transform(x)[0], indices_to_position_transform(x)[1])
        one_to_two_indices_offset = (-one_to_two_indices_offset[0], one_to_two_indices_offset[1])
    if one_to_two_indices_offset[1] == -one_to_two_position_offset[1]:
        # Flip y
        indices_to_position_transform = lambda x, indices_to_position_transform=indices_to_position_transform: (indices_to_position_transform(x)[0], -indices_to_position_transform(x)[1])
        one_to_two_indices_offset = (one_to_two_indices_offset[0], -one_to_two_indices_offset[1])
    assert one_to_two_indices_offset == one_to_two_position_offset
    # Move the layout
    repositioned_one = indices_to_position_transform(one_indices)
    movement = (one_position[0] - repositioned_one[0], one_position[1] - repositioned_one[1])
    indices_to_position_transform = lambda x, indices_to_position_transform=indices_to_position_transform: (indices_to_position_transform(x)[0] + movement[0], indices_to_position_transform(x)[1] + movement[1])
    assert indices_to_position_transform(one_indices) == one_position
    assert indices_to_position_transform(two_indices) == two_position
    assert indices_to_position_transform(three_indices) == three_position
    twenty_twenty_six_indices = sum(
        (
            [
                (x, y)
                for x, val in enumerate(line)
                if val == "2026"
            ]
            for y, line in enumerate(layout)),
        []
    )[0]
    return ",".join(map(str, indices_to_position_transform(twenty_twenty_six_indices)))



if __name__ == "__main__":
    print(part_one("""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""))
    with open("input 6.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
