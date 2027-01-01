#!/usr/bin/env python


import ast

from utils import pp_day, time_it

# --------------------------------------------------------------------------------
# p1
# --------------------------------------------------------------------------------


def parse_content(content: str) -> list[str]:
    return content.splitlines()


def p1(content: str) -> int:
    lines = parse_content(content)
    return 10


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 9: All in a Single Night")
assert time_it(p1, "data/09_sample.txt") == 605
# assert time_it(p1, "data/09_input.txt") == 1350
# assert time_it(p2, "data/09_sample.txt") == 19
# assert time_it(p2, "data/09_input.txt") == 2085
