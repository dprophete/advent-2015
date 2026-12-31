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
    count = 0
    for line in lines:
        len_str_lit: int = len(line)
        len_str: int = len(ast.literal_eval(line))
        count += len_str_lit - len_str
    return count


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


def p2(content: str) -> int:
    lines = parse_content(content)
    count = 0
    for line in lines:
        len_str_lit: int = len(line)
        len_encoded_lit: int = len(repr(line).replace('"', '\\"').replace("'", '"'))
        count += len_encoded_lit - len_str_lit
    return count


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 8: Matchsticks")
assert time_it(p1, "p1", "data/08_input.txt") == 1350
assert time_it(p2, "p2", "data/08_sample.txt") == 19
assert time_it(p2, "p2", "data/08_input.txt") == 2085
