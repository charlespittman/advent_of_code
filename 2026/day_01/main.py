#! /usr/bin/env python
# https://adventofcode.com/2026/day/1

from collections import Counter

DEBUG = False


def get_input(use_sample_data=False):
    result = None
    test_input = [
        "57",
        "57",
        "55",
        "57",
        "76",
        "78",
        "57",
        "45",
        "43",
        "78",
        "43",
        "76",
        "43",
        "78",
        "57",
        "45",
        "57",
        "76",
        "43",
        "43",
        "76",
    ]

    if use_sample_data:
        result = test_input
    else:
        with open("input") as f:
            result = [line.strip() for line in f.readlines()]
    return result


def parse_input(lines):
    pass


def part1(top_three) -> int:
    result = 1
    for item in top_three:
        result *= item
    return result


def part2() -> None:
    pass


if __name__ == "__main__":
    data = get_input(use_sample_data=False)
    counts = Counter(data)

    sorted_counts = dict(
        sorted(counts.items(), key=lambda count: count[1], reverse=True)
    )
    top_three = [int(s[0]) for s in list(sorted_counts.items())[:3]]

    print("Part 1")
    print(part1(top_three))

    print("Part 2")
