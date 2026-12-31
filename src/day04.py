#!/usr/bin/env python


import hashlib

from utils import pp_day, time_it

# --------------------------------------------------------------------------------
# p1
# --------------------------------------------------------------------------------


def p1(content: str) -> int:
    key = content
    i = 0
    while True:
        hash = hashlib.md5(f"{key}{i}".encode()).hexdigest()
        if hash.startswith("00000"):
            return i
        i += 1


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


def p2(content: str) -> int:
    key = content
    i = 0
    while True:
        hash = hashlib.md5(f"{key}{i}".encode()).hexdigest()
        if hash.startswith("000000"):
            return i
        i += 1


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 4: The Ideal Stocking Stuffer")
assert time_it(p1, "p1", "data/04_input.txt") == 346386
assert time_it(p2, "p2", "data/04_input.txt") == 9958218
