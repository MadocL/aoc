from itertools import batched
from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print


def search_shortest_sequence(barcodes: list[str]) -> list[int]:
    shortest_sequences_length = []

    for barcode in barcodes:
        unique_colors = set(barcode)
        if "?" in unique_colors:
            unique_colors.remove("?")
        i = len(unique_colors)  # minimum number of colors needed
        if i in [0, 1]:
            shortest_sequences_length.append(1)
        else:
            while i <= len(barcode):
                barcode_chunks = list(batched(barcode, i))
                if "?" in barcode:
                    different_values_at_same_index = False
                    j = 0
                    while j < i and not different_values_at_same_index:
                        values_at_pos_j = set(chunk[j] for chunk in barcode_chunks if len(chunk) > j)
                        if "?" in values_at_pos_j:
                            values_at_pos_j.remove("?")
                        if len(values_at_pos_j) > 1:
                            different_values_at_same_index = True
                        j += 1
                    if different_values_at_same_index:
                        # this size of batch can't reveal equal batches,
                        # even using diferent values for the "joker" values "?"
                        # because same index contains different barcode colors in at least two batches
                        i += 1
                        continue
                    break
                if (
                    all(chunk == barcode_chunks[0] for chunk in barcode_chunks if len(chunk) == i)
                    and barcode_chunks[-1] == barcode_chunks[0][:len(barcode_chunks[-1])]
                ):
                    break
                i += 1
            shortest_sequences_length.append(i)
    return shortest_sequences_length


def part1(inputs) -> int:
    shortest_sequences_length = search_shortest_sequence(inputs)
    print(shortest_sequences_length)
    return sum(shortest_sequences_length)


def part2(inputs) -> int:
    shortest_sequences_length = search_shortest_sequence([''.join(inputs)])
    print(shortest_sequences_length)
    return sum(shortest_sequences_length)


FILENAME = "day04s.txt"
# FILENAME = "day04.txt"

parsed_inputs = [line.strip() for line in load_file("2026/inputs/", FILENAME)]

line_by_line_print(parsed_inputs)
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs)}")
