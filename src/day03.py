#!/usr/bin/env python


from matrix import Point, add
from utils import pp_day, time_it

# --------------------------------------------------------------------------------
# p1
# --------------------------------------------------------------------------------

map_dir = {
    "^": (0, 1),
    "v": (0, -1),
    ">": (1, 0),
    "<": (-1, 0),
}


def p1(content: str) -> int:
    pos = (0, 0)
    visited: set[Point] = {pos}
    for c in content:
        pos = add(pos, map_dir[c])
        visited.add(pos)

    return len(visited)


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


def p2(content: str) -> int:
    pos1 = (0, 0)
    pos2 = (0, 0)
    visited: set[Point] = {pos1, pos2}
    fist_santa = True
    for c in content:
        if fist_santa:
            pos1 = add(pos1, map_dir[c])
            visited.add(pos1)
        else:
            pos2 = add(pos2, map_dir[c])
            visited.add(pos2)
        fist_santa = not fist_santa

    return len(visited)


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 3: Perfectly Spherical Houses in a Vacuum")
assert time_it(p1, "p1", "data/03_input.txt") == 2592
assert time_it(p2, "p2", "data/03_input.txt") == 2360
