#!/usr/bin/env python


from typing import Literal

from matrix import Point
from utils import pp_day, time_it
from dataclasses import dataclass

type Inst = Literal["on", "off", "toggle"]


@dataclass
class Instruction:
    inst: Inst
    tl: Point
    br: Point


# --------------------------------------------------------------------------------
# p1
# --------------------------------------------------------------------------------


size = 1000


def parse_point(point_str: str) -> Point:
    x, y = map(int, point_str.split(","))
    return (x, y)


def parse_line(line: str) -> Instruction:
    parts = line.split(" ")
    if parts[0] == "toggle":
        return Instruction("toggle", parse_point(parts[1]), parse_point(parts[3]))
    elif parts[1] == "on":
        return Instruction("on", parse_point(parts[2]), parse_point(parts[4]))
    elif parts[1] == "off":
        return Instruction("off", parse_point(parts[2]), parse_point(parts[4]))
    else:
        raise ValueError(f"Unknown instruction: {line}")


def parse_content(content: str) -> list[Instruction]:
    return [parse_line(line) for line in content.splitlines()]


def p1(content: str) -> int:
    instructions = parse_content(content)
    grid = [[False for _ in range(size)] for _ in range(size)]

    for instruction in instructions:
        (x0, y0) = instruction.tl
        (x1, y1) = instruction.br
        inst = instruction.inst
        if inst == "on":
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    grid[x][y] = True
        elif inst == "off":
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    grid[x][y] = False
        elif inst == "toggle":
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    grid[x][y] = not grid[x][y]

    return sum(sum(row) for row in grid)


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


def p2(content: str) -> int:
    instructions = parse_content(content)
    grid = [[0 for _ in range(size)] for _ in range(size)]

    for instruction in instructions:
        (x0, y0) = instruction.tl
        (x1, y1) = instruction.br
        inst = instruction.inst
        if inst == "on":
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    grid[x][y] += 1
        elif inst == "off":
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    grid[x][y] = max(0, grid[x][y] - 1)
        elif inst == "toggle":
            for x in range(x0, x1 + 1):
                for y in range(y0, y1 + 1):
                    grid[x][y] += 2

    return sum(sum(row) for row in grid)


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 6: Probably a Fire Hazard")
assert time_it(p1, "p1", "data/06_input.txt") == 569999
assert time_it(p2, "p2", "data/06_input.txt") == 17836115
