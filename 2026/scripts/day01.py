from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print


def custom_sort(items: list, reverse: bool) -> list:
    """recursive merge sort, using second element of tuple as key"""
    if len(items) <= 1:
        return items

    a, b = custom_sort(items[:len(items) // 2], reverse), custom_sort(items[len(items) // 2:], reverse)
    i = j = 0
    result = []
    while i < len(a) and j < len(b):
        if (a[i][1] < b[j][1] and not reverse) or (a[i][1] > b[j][1] and reverse):
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    if i == len(a):
        for k in range(j, len(b)):
            result.append(b[k])
    elif j == len(b):
        for k in range(i, len(a)):
            result.append(a[k])
    return result


def compute_sorted_nbs_by_ocurrence(inputs: list[int], reverse: bool = False) -> list[tuple[int, int]]:
    ocurrences = {}
    for nb in inputs:
        if nb in ocurrences:
            ocurrences[nb] += 1
        else:
            ocurrences[nb] = 1
    # return sorted(ocurrences.items(), key=lambda x: x[1], reverse=reverse)
    return custom_sort(list(ocurrences.items()), reverse=reverse)


def part1(inputs) -> int:
    sorted_nbs_by_ocurrence = compute_sorted_nbs_by_ocurrence(inputs, True)
    return (
        sorted_nbs_by_ocurrence[0][0] *
        sorted_nbs_by_ocurrence[1][0] *
        sorted_nbs_by_ocurrence[2][0]
    )


def part2(inputs) -> int:
    sorted_nbs_by_ocurrence = compute_sorted_nbs_by_ocurrence(inputs)
    return (
        sorted_nbs_by_ocurrence[0][0] *
        sorted_nbs_by_ocurrence[1][0] *
        sorted_nbs_by_ocurrence[2][0]
    )


FILENAME = "day01s.txt"
# FILENAME = "day01.txt"

parsed_inputs = [int(line) for line in load_file("2026/inputs/", FILENAME)]

line_by_line_print(parsed_inputs)
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs)}")
