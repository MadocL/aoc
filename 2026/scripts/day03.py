from utils.load_inputs import load_file, load_matrix
from utils.pretty_printing import matrix_print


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


def search_all_squares(tree_positions):
    """including non grid aligned ones"""
    squares = []

    for x, y in tree_positions:
        for x2, y2 in tree_positions:
            if x != x2 or y != y2:
                x_delta = x2 - x
                y_delta = y2 - y

                third_point = (x-y_delta, y+x_delta)
                fourth_point = (x2-y_delta, y2+x_delta)
                square = set([(x, y), (x2, y2), third_point, fourth_point])
                if (
                    third_point in tree_positions and
                    fourth_point in tree_positions and
                    square not in squares
                ):
                    squares.append(square)

    return squares

def part1(inputs) -> int:
    squares = search_squares(search_trees(inputs))
    for square in squares:
        matrix_print(inputs, char_to_reverse=list(square))
    return len(squares)


def part2(inputs) -> int:
    squares = search_all_squares(search_trees(inputs))
    for square in squares:
        matrix_print(inputs, char_to_reverse=list(square))
    return len(squares)


FILENAME = "day03s2.txt"
# FILENAME = "day03.txt"

parsed_inputs = load_matrix(load_file("2026/inputs/", FILENAME))

matrix_print(parsed_inputs)
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs)}")
