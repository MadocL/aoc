from enum import IntEnum
from statistics import mean
from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print


class LocationType(IntEnum):
    ABSOLUTE = 0
    RELATIVE = 1
    BETWEEN = 2


def parse_inputs(raw_inputs: list[str]) -> dict[str, tuple]:
    parsed_inputs = {}
    for raw_instruction in raw_inputs:
        raw_instruction = raw_instruction.strip()
        location_id = raw_instruction.split(" ")[0]
        if "is at" in raw_instruction:  # absolute location
            coords = [int(coordinate) for coordinate in raw_instruction.split(" is at ")[1].split(",")]
            parsed_inputs[location_id] = (LocationType.ABSOLUTE, coords)
        elif "is between" in raw_instruction:  # location equidistant from two points
            points = raw_instruction.split(" is between ")[1].split(" and ")
            parsed_inputs[location_id] = (LocationType.BETWEEN, points[0], points[1])
        else:  # relative location
            base_point = raw_instruction.split(" ")[-1]
            coords_delta = raw_instruction.split(" is ")[1].split(" from ")[0].split(",")
            delta_x = int(coords_delta[0][1:]) if coords_delta[0][0] == "+" else -int(coords_delta[0][1:])
            delta_y = int(coords_delta[1][1:]) if coords_delta[1][0] == "+" else -int(coords_delta[1][1:])
            parsed_inputs[location_id] = (LocationType.RELATIVE, base_point, (delta_x, delta_y))
        # print(f"{location_id}: {parsed_inputs[location_id]}", end='\n\n')
    return parsed_inputs


def find_location(location_id: str, inputs: dict[str, tuple]) -> tuple[int, int]:
    location_def = inputs[location_id]

    if location_def[0] is LocationType.RELATIVE:
        base_point_location = find_location(location_def[1], inputs)
        return (
            base_point_location[0] + location_def[2][0],
            base_point_location[1] + location_def[2][1]
        )

    if location_def[0] is LocationType.BETWEEN:
        first_point_location = find_location(location_def[1], inputs)
        second_point_location = find_location(location_def[2], inputs)
        return (
            int(mean([first_point_location[0], second_point_location[0]])),
            int(mean([first_point_location[1], second_point_location[1]])),
        )
    # absolute position
    return location_def[1]


def part1(inputs: dict[str, tuple]) -> str:
    location = find_location("SHOVEL", inputs)
    return f"{location[0]},{location[1]}"


def part2(inputs) -> int:
    # this fucking X doesn't exist in inputs
    location = find_location("X", inputs)
    return f"{location[0]},{location[1]}"


FILENAME = "day07s.txt"
FILENAME = "day07.txt"

raw_inputs = load_file("2026/inputs/", FILENAME)
parsed_inputs = parse_inputs(raw_inputs)

line_by_line_print(parsed_inputs.items())
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs)}")
