from functools import cache

from utils import *

# from sympy import Eq, symbols
# from sympy.solvers.solveset import linsolve as solve
#
#
# def line_to_equation_and_vars(line: str) -> tuple[list[Eq], list[str]]:
#     variable_name, definition = line.split(" is ")
#     x_var, y_var = symbols(f"{variable_name}_x {variable_name}_y")
#     definition_args = definition.split()
#     match definition_args[0]:
#         case "at":
#             x, y = definition_args[1].split(",")
#             return [
#                 Eq(x_var, int(x)),
#                 Eq(y_var, int(y))
#             ], []
#         case "between":
#             first, _, second = definition_args[1:]
#             return [
#                 Eq(x_var, (symbols(f"{first}_x") + symbols(f"{second}_x")) / 2),
#                 Eq(y_var, (symbols(f"{first}_y") + symbols(f"{second}_y")) / 2)
#             ], [first, second]
#         case _:  # from
#             delta, _, other = definition_args
#             delta_x, delta_y = delta.split(",")
#             return [
#                 Eq(x_var, symbols(f"{other}_x") + int(delta_x)),
#                 Eq(y_var, symbols(f"{other}_y") + int(delta_y))
#             ], [other]


@cache
def solve(lines: frozendict[str, str], location: str) -> tuple[int, int]:
    """Recursively find the location of a place"""
    definition = lines[location]
    definition_args = definition.split()
    match definition_args[0]:
        case "at":
            x, y = definition_args[1].split(",")
            return int(x), int(y)
        case "between":
            first, _, second = definition_args[1:]
            first_x, first_y = solve(lines, first)
            second_x, second_y = solve(lines, second)
            return (first_x + second_x) // 2, (first_y + second_y) // 2
        case _:  # from
            delta, _, other = definition_args
            delta_x, delta_y = delta.split(",")
            other_x, other_y = solve(lines, other)
            return other_x + int(delta_x), other_y + int(delta_y)


def part_one(provided_input: str) -> object:
    """Use solve on SHOVEL"""
    lines = frozendict({k: v for (k, v) in (line.split(" is ") for line in provided_input.splitlines())})
    # equations = []
    # gotten_vars = set()
    # ungotten_vars = {"SHOVEL"}
    # while ungotten_vars:
    #     new_ungotten_vars = set()
    #     for var in ungotten_vars:
    #         print(var)
    #         eqs, vars = line_to_equation_and_vars([l for l in lines if l.startswith(f"{var} ")][0])
    #         equations += eqs
    #         new_ungotten_vars.update(v for v in vars if v not in gotten_vars and v not in ungotten_vars)
    #     ungotten_vars = new_ungotten_vars
    # pass
    return ",".join(map(str, solve(lines, "SHOVEL")))


def part_two(provided_input: str) -> object:
    pass


if __name__ == "__main__":
#     print(part_one("""A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B"""))
    with open("input 7.txt") as f:
        problem_input = f.read()
    print(part_one(problem_input))
    print(part_two(problem_input))
