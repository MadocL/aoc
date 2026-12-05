from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print


def part1(inputs) -> int:
    return 0


def part2(inputs) -> int:
    return 0


FILENAME = "dayXXs.txt"
# FILENAME = "dayXX.txt"

parsed_inputs = [line for line in load_file("2026/inputs/", FILENAME)]

line_by_line_print(parsed_inputs)
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs)}")
