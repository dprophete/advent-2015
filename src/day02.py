#!/usr/bin/env python


from utils import pp_day, time_it

# --------------------------------------------------------------------------------
# p1
# --------------------------------------------------------------------------------


def parse_line(line: str) -> tuple[int, int, int]:
    [l, w, h] = line.split("x")
    return int(l), int(w), int(h)


def parse_content(content: str) -> list[tuple[int, int, int]]:
    return [parse_line(line) for line in content.splitlines()]


def p1(content: str) -> int:
    lines = parse_content(content)
    total_area = 0
    for line in lines:
        l, w, h = line
        area = 2 * l * w + 2 * w * h + 2 * h * l
        slack = min(l * w, w * h, h * l)
        total_area += area + slack

    return total_area


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


def p2(content: str) -> int:
    lines = parse_content(content)
    total_length = 0
    for line in lines:
        l, w, h = line
        ribbon = 2 * min(l + w, w + h, h + l)
        bow = l * w * h
        total_length += ribbon + bow

    return total_length


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 2: I Was Told There Would Be No Math")
assert time_it(p1, "p1", "data/02_input.txt") == 1598415
assert time_it(p2, "p2", "data/02_input.txt") == 3812909
