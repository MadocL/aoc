from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print

INIT_POSITION = 'r'
WAYPOINTS_ORDER = ["r", "o", "y", "g", "b", "v"]


def rearrange_waypoints_list(inputs: list, waypoints_order: list[str], init_position: str) -> list[str]:
    current_position = waypoints_order.index(init_position)
    new_order = []
    while len(inputs) > 0:
        waypoints_sorted_by_distance = sorted(
            waypoints_order,
            key=lambda x: (
                distance
                if (distance := waypoints_order.index(x) - current_position) > 0
                else distance + len(waypoints_order)
            ),
            reverse=True,
        )
        i = 0
        is_sorted_waypoint_at_i_present = False
        while is_sorted_waypoint_at_i_present is False and i < len(waypoints_sorted_by_distance):
            try:
                best_waypoint_index_in_inputs = inputs.index(waypoints_sorted_by_distance[i])
                is_sorted_waypoint_at_i_present = True
            except ValueError:
                i += 1
        assert best_waypoint_index_in_inputs is not None
        current_position = waypoints_order.index(inputs[best_waypoint_index_in_inputs])
        new_order.append(inputs.pop(best_waypoint_index_in_inputs))
    return new_order


def compute_distance(inputs, waypoints_order: list[str], init_position: str):
    total = 0
    current_position = waypoints_order.index(init_position)
    for next_waypoint in inputs:
        next_waypoint_index = waypoints_order.index(next_waypoint)
        distance = next_waypoint_index - current_position
        if distance == 0:
            total += len(waypoints_order)
        elif distance < 0:
            total += len(waypoints_order) + distance
            current_position = next_waypoint_index
        else:
            total += distance
            current_position = next_waypoint_index
    return total


def part1(inputs) -> int:
    return compute_distance(inputs, WAYPOINTS_ORDER, INIT_POSITION)


def part2(inputs) -> int:
    rearranged_waypoints_list = rearrange_waypoints_list(list(input_), WAYPOINTS_ORDER, INIT_POSITION)
    return compute_distance(rearranged_waypoints_list, WAYPOINTS_ORDER, INIT_POSITION)


FILENAME = "day02s.txt"
FILENAME = "day02.txt"

parsed_inputs = [
    line.replace("\n", "")
    for line in load_file("2026/inputs/", FILENAME)
]

# line_by_line_print(parsed_inputs)
print("Part 1: ")
for input_ in parsed_inputs:
    print(f"  {part1(input_)}")

print("Part 2: ")
for input_ in parsed_inputs:
    print(f"  {part2(input_)}")
