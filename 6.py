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
    pass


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
