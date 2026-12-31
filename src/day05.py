#!/usr/bin/env python


from utils import pp_day, time_it

# --------------------------------------------------------------------------------
# p1
# --------------------------------------------------------------------------------

vowels = "aeiou"
forbidden = ["ab", "cd", "pq", "xy"]


def parse_content(content: str) -> list[str]:
    return content.splitlines()


def is_nice(s: str) -> bool:
    vowel_count = sum(1 for c in s if c in vowels)
    if vowel_count < 3:
        return False
    has_double_letter = any(s[i] == s[i + 1] for i in range(len(s) - 1))
    if not has_double_letter:
        return False
    has_forbidden_substring = any(True for f in forbidden if f in s)
    return not has_forbidden_substring


def p1(content: str) -> int:
    lines = parse_content(content)
    return sum(is_nice(line) for line in lines)


# --------------------------------------------------------------------------------
# p2
# --------------------------------------------------------------------------------


def is_nice2(s: str) -> bool:
    # check same letter with one letter between
    has_non_overlapping_pair = any(s[i] == s[i + 2] for i in range(len(s) - 2))
    if not has_non_overlapping_pair:
        return False

    # check pair of letters that appears at least twice without overlapping
    for p in range(len(s) - 1):
        pair = s[p : p + 2]
        if pair in s[p + 2 :]:
            return True
    return False


def p2(content: str) -> int:
    lines = parse_content(content)
    return sum(is_nice2(line) for line in lines)


# --------------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------------

pp_day("Day 5: Doesn't He Have Intern-Elves For This?")
assert time_it(p1, "p1", "data/05_input.txt") == 255
assert time_it(p2, "p2", "data/05_input.txt") == 55
