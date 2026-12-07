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

    return dict(all_connections_by_light_id)


def part1(inputs) -> int:
    all_connections_by_light_id = get_all_connections_by_light_id(inputs)
    line_by_line_print(all_connections_by_light_id.items())

    lights_at_center = dict(
        filter(
            lambda x: len(x[1]) == 4,
            all_connections_by_light_id.items()
        )
    )

    while len(lights_at_center.keys()) > 1:
        lights_at_center = dict(
            filter(
                lambda x: all(lights_at_center.get(connected_light) for connected_light in x[1]),
                lights_at_center.items()
            )
        )

    return list(lights_at_center.keys())[0]


def search_direct_paths_to_grid_bound(all_connections_by_light_id, start_ligth_id) -> list[list[int]]:
    """
    this function explore the lights graph from the start_light_id to the borders of the graph
    it returns the four straight paths (list of visited light along the way) from the start, corresponding to the four
    possible directions from the start (the four directly connected lights)

    to explore the graph and return straight-lined paths, i based myself on some postulates:
        - each light has four neighbours
        - one of this neighbours is the previous light, it would make me backtrack so i ignore it
        - two of them are neighbours on the side, only them share a neighbour with one of the neighbours of the previous
            light, i ignore them
        - the last one is the good one

    as soon as i reach a light with less than four connected lights, i stop the loop as i reached the grid border
    """
    paths = []
    for connected_light in all_connections_by_light_id[start_ligth_id]:
        previous_light = start_ligth_id
        current_light = connected_light
        path = [connected_light]
        while len(all_connections_by_light_id[current_light]) == 4:
            next_light = list(filter(
                lambda next_light: next_light != previous_light and len(
                    all_connections_by_light_id[next_light].intersection(
                        all_connections_by_light_id[previous_light]
                    )
                ) == 1,
                all_connections_by_light_id[current_light]
            ))[0]
            previous_light = current_light
            current_light = next_light
            path.append(next_light)
        paths.append(path)
    return paths


def part2(inputs, fixed_ligths, searched_light) -> int:
    all_connections_by_light_id = get_all_connections_by_light_id(inputs)
    first_fixed_light = fixed_ligths[0]
    second_fixed_light = fixed_ligths[1]

    direct_paths_to_grid_bound = {}
    for light in [
        searched_light,
        first_fixed_light[0],
        second_fixed_light[0]
    ]:
        direct_paths_to_grid_bound[light] = search_direct_paths_to_grid_bound(
            all_connections_by_light_id, light
        )
        line_by_line_print(direct_paths_to_grid_bound[light])

    # find crossing paths
    deltas = []
    for sl_path in direct_paths_to_grid_bound[searched_light]:
        for ffl_path in direct_paths_to_grid_bound[first_fixed_light[0]]:
            intersection = set(sl_path).intersection(set(ffl_path))
            if len(intersection) == 1:
                deltas.append(sl_path.index(list(intersection)[0]) + 1)
                deltas.append(ffl_path.index(list(intersection)[0]) + 1)
                print(f"crossed at {intersection}")
            if len(intersection) > 1:
                # this edge case does not happen in my inputs
                print(f"aligned on {intersection}")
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
    for sl_path in direct_paths_to_grid_bound[searched_light]:
        for sfl_path in direct_paths_to_grid_bound[second_fixed_light[0]]:
            intersection = set(sl_path).intersection(set(sfl_path))
            if len(intersection) == 1:
                deltas.append(sl_path.index(list(intersection)[0]) + 1)
                deltas.append(sfl_path.index(list(intersection)[0]) + 1)
                print(f"crossed at {intersection}")
            if len(intersection) > 1:
                # this edge case does not happen in my inputs
                print(f"aligned on {intersection}")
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

    # 46,38 is the solution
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
