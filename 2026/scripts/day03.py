from utils.load_inputs import load_file, load_matrix
from utils.pretty_printing import line_by_line_print


def search_trees(matrix):
    tree_positions = []
    for row in range(len(matrix)):
        for col in range(len(matrix[row])):
            if matrix[row][col] == "#":
                tree_positions.append((row, col))
    return tree_positions


def flatten_list(l: list[list]) -> list:
    return [item for sublist in l for item in sublist]


def search_squares(tree_positions):
    squares = []
    for x, y in tree_positions:
        diag_coordinates = flatten_list([
            [
                (x+i, y+i),
                (x+i, y-i),
                (x-i, y+i),
                (x-i, y-i),
            ] for i in range(max([x+1, y+1]))
        ])
        diag_trees_coordinates = set(diag_coordinates).intersection(set(tree_positions))

        for x2, y2 in diag_trees_coordinates:
            coords_set = set([(x, y), (x2, y2), (x, y2), (x2, y)])
            if (
                x != x2 and y != y2 and
                (x, y2) in tree_positions and
                (x2, y) in tree_positions and
                coords_set not in squares
            ):
                squares.append(coords_set)

    return squares


def part1(inputs) -> int:
    squares = search_squares(search_trees(inputs))
    line_by_line_print(squares)
    return len(squares)


def part2(inputs) -> int:
    return 0


FILENAME = "day03s.txt"
# FILENAME = "day03.txt"

parsed_inputs = load_matrix(load_file("2026/inputs/", FILENAME))

line_by_line_print(parsed_inputs)
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs)}")
