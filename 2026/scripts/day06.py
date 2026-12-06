from collections import defaultdict
import math
from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print


FIXED_LIGHTS = [
    (1, (11, 20)),
    (2, (10, 22)),
    (3, (12, 20)),
]
FIXED_LIGHTS = [
    (1, (47, 30)),
    (2, (29, 59)),
    (3, (56, 35)),
]


def get_all_connections_by_light_id(inputs):
    all_connections_by_light_id = defaultdict(list)
    for light_id, connected_lights in inputs:
        all_connections_by_light_id[light_id].extend(connected_lights)

        for connected_light in connected_lights:
            all_connections_by_light_id[connected_light].append(light_id)

    for light_id in all_connections_by_light_id.keys():
        all_connections_by_light_id[light_id] = set(all_connections_by_light_id[light_id])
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


def search_paths_to_grid_bound(all_connections_by_light_id, start_ligth_id) -> list[list]:
    paths = []
    for connected_light in all_connections_by_light_id[start_ligth_id]:
        previous_light = start_ligth_id
        current_light = connected_light
        path = [connected_light]
        while len(all_connections_by_light_id[current_light]) == 4:
            next_lights = all_connections_by_light_id[current_light]
            # print(f"{previous_light=} {all_connections_by_light_id[previous_light]}")
            # print(f"{current_light=}")
            # print(f"{next_lights=}")
            # temp_print = list(next_lights)
            # print(f"1. {temp_print[0]} {all_connections_by_light_id[temp_print[0]]}")
            # print(f"2. {temp_print[1]} {all_connections_by_light_id[temp_print[1]]}")
            # print(f"3. {temp_print[2]} {all_connections_by_light_id[temp_print[2]]}")
            # print(f"4. {temp_print[3]} {all_connections_by_light_id[temp_print[3]]}")
            next_light = list(filter(
                lambda next_light: next_light != previous_light and len(
                    all_connections_by_light_id[next_light].intersection(
                        all_connections_by_light_id[previous_light]
                    )
                ) == 1,
                next_lights
            ))[0]
            previous_light = current_light
            current_light = next_light
            path.append(next_light)
        paths.append(path)
    return paths


def part2(inputs, fixed_ligths, searched_light) -> int:
    all_connections_by_light_id = get_all_connections_by_light_id(inputs)
    grid_size = int(math.sqrt(len(all_connections_by_light_id.keys())))
    grid = [[None]*grid_size for _ in range(grid_size)]

    max_coord_x = max(coords[0] for _, coords in fixed_ligths)
    max_coord_y = max(coords[1] for _, coords in fixed_ligths)

    offset_x = max_coord_x - grid_size + 1
    offset_y = max_coord_y - grid_size + 1

    for light_id, coords in fixed_ligths:
        grid[coords[0]-offset_x][coords[1]-offset_y] = light_id

    print(searched_light)
    searched_light_paths = search_paths_to_grid_bound(all_connections_by_light_id, searched_light)
    line_by_line_print(searched_light_paths)
    first_fixed_ligth_paths = search_paths_to_grid_bound(all_connections_by_light_id, fixed_ligths[0][0])
    line_by_line_print(first_fixed_ligth_paths)

    # find crossing paths
    deltas = []
    for sl_path in searched_light_paths:
        for ffl_path in first_fixed_ligth_paths:
            intersection = set(sl_path).intersection(set(ffl_path))
            if len(intersection) == 1:
                deltas.append(sl_path.index(list(intersection)[0]) + 1)
                deltas.append(ffl_path.index(list(intersection)[0]) + 1)
                print(f"crossed at {intersection}")
            if len(intersection) > 1:
                print(f"aligned to at {intersection}")
                # flemme d'implémenter ce cas, peu de chance qu'il apparaisse dans mon input
    print(deltas)  # [1, 8, 8, 1]
    # ffl: 47, 30
    # 1, 8 -> 48, 38
    # -1, 8 -> 46, 38 !!
    # 1, -8 -> 48, 22
    # -1, -8 -> 46, 22

    # 8, 1 -> 55, 31
    # -8, 1 -> 39, 31
    # 8, -1 -> 55, 29
    # -8, -1 -> 39, 29

    deltas = []
    second_fixed_ligth_paths = search_paths_to_grid_bound(all_connections_by_light_id, fixed_ligths[1][0])
    for sl_path in searched_light_paths:
        for sfl_path in second_fixed_ligth_paths:
            intersection = set(sl_path).intersection(set(sfl_path))
            if len(intersection) == 1:
                deltas.append(sl_path.index(list(intersection)[0]) + 1)
                deltas.append(sfl_path.index(list(intersection)[0]) + 1)
                print(f"crossed at {intersection}")
            if len(intersection) > 1:
                print(f"aligned to at {intersection}")
                # flemme d'implémenter ce cas, peu de chance qu'il apparaisse dans mon input
    print(deltas)  # [21, 17, 17, 21]
    # ffl: 29, 59
    # 21, 17 -> 50, 76
    # -21, 17 -> 8, 76
    # 21, -17 -> 50, 42
    # -21, -17 -> 8, 42

    # 17, 21 -> 46, 70
    # -17, 21 -> 12, 70
    # 17, -21 -> 46, 38 !!
    # -17, -21 -> 12, 38

    # 46, 38 is the solution
    return 0


FILENAME = "day06s.txt"
FILENAME = "day06.txt"

parsed_inputs = [
    (int(line.split("-")[0]), [int(id) for id in line.split("-")[1].strip().split(",")])
    for line in load_file("2026/inputs/", FILENAME)
]

# line_by_line_print(parsed_inputs)
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs, FIXED_LIGHTS, searched_light=2026)}")
