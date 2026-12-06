from itertools import product
from utils.load_inputs import load_file
from utils.pretty_printing import line_by_line_print


def apply_button(result: int, button: str) -> int:
    if "*" in button:
        new_result = result * int(button[1:])
    elif "/" in button:
        new_result = result // int(button[1:])
    elif "->" in button:
        from_ = button.split("->")[0]
        to = button.split("->")[1]
        new_result = []
        for char in str(result):
            if char == from_:
                new_result.append(to)
            else:
                new_result.append(char)
        new_result = int("".join(new_result))
    elif "oct" == button:
        new_result = int(oct(result)[2:])
    elif "bksp" == button:
        new_result = str(result)[:-1]
        new_result = int(new_result if len(new_result) > 0 else "0")
    else:  # single integer
        new_result = int(f"{result}{button}")
    return new_result


def part1(inputs) -> int:
    results = set()
    for buttons in product(inputs, repeat=3):
        result = 0
        for button in buttons:
            result = apply_button(result, button)
        results.add(result)
    print(results)
    return sum(results)


def part2(inputs) -> int:
    cache = {}

    for button in inputs:
        cache[f"0|{button}"] = apply_button(0, button)

    previous_cache_size = None
    while previous_cache_size != len(cache.values()):

        print(f"{previous_cache_size} {sum(cache.values())}")
        temp_cache = {}
        previous_cache_size = len(cache.values())
        for cache_result in cache.values():
            for button in inputs:
                if cache.get(f"{cache_result}|{button}") is None:
                    temp_cache[f"{cache_result}|{button}"] = apply_button(cache_result, button)

        for key, value in temp_cache.items():
            if len(str(value)) <= 4:
                cache[key] = value
            else:
                cache[key] = int(key.split("|")[0])

    return sum(set(cache.values()))


FILENAME = "day05s.txt"
# FILENAME = "day05.txt"

parsed_inputs = [
    value.strip("[]")
    for value in load_file("2026/inputs/", FILENAME)[0].strip().split(" ")
]

line_by_line_print(parsed_inputs)
print(f"Part 1: {part1(parsed_inputs)}")
print(f"Part 2: {part2(parsed_inputs)}")
