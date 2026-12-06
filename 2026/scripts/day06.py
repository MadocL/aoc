from collections import defaultdict
from math import sqrt
from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print, matrix_print


FIXED_LIGHTS = [
    (1, (11, 20)),
    (2, (10, 22)),
    (3, (12, 20)),
]
# FIXED_LIGHTS = [
#     (1, (47, 30)),
#     (2, (29, 59)),
#     (3, (56, 35)),
# ]


def get_all_connections_by_light_id(inputs):
    all_connections_by_light_id = defaultdict(list)
    for light_id, connected_lights in inputs:
        all_connections_by_light_id[light_id].extend(connected_lights)

        for connected_light in connected_lights:
            all_connections_by_light_id[connected_light].append(light_id)

    line_by_line_print(all_connections_by_light_id.items())
    return dict(all_connections_by_light_id)


def part1(inputs) -> int:
    all_connections_by_light_id = get_all_connections_by_light_id(inputs)
    lights_at_center = dict(
        filter(
            lambda x: len(x[1]) == 4,
            all_connections_by_light_id.items()
        )
    )
    print(lights_at_center)

    while len(lights_at_center.keys()) > 1:
        lights_at_center = dict(
            filter(
                lambda x: all(lights_at_center.get(connected_light) for connected_light in x[1]),
                lights_at_center.items()
            )
        )

    return list(lights_at_center.keys())[0]


def part2(inputs, center, fixed_ligths) -> int:
    all_connections_by_light_id = get_all_connections_by_light_id(inputs)
    grid_size = int(sqrt(len(all_connections_by_light_id.keys())))
    grid = [[None]*grid_size for _ in range(grid_size)]

    max_coord_x = max(coords[0] for _, coords in fixed_ligths)
    max_coord_y = max(coords[1] for _, coords in fixed_ligths)

    offset_x = max_coord_x - grid_size + 1
    offset_y = max_coord_y - grid_size + 1

    for light_id, coords in fixed_ligths:
        grid[coords[0]-offset_x][coords[1]-offset_y] = light_id

    for light_id, connections in all_connections_by_light_id.items():
        if light_id not in fixed_ligths:
            pass

    matrix_print(grid)
    return 0


FILENAME = "day06s.txt"
# FILENAME = "day06.txt"

parsed_inputs = [
    (int(line.split("-")[0]), [int(id) for id in line.split("-")[1].strip().split(",")])
    for line in load_file("2026/inputs/", FILENAME)
]

line_by_line_print(parsed_inputs)
center = part1(parsed_inputs)

print(f"Part 1: {center}")
print(f"Part 2: {part2(parsed_inputs, center, FIXED_LIGHTS)}")
