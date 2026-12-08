from utils.load_inputs import load_file


def part1(seed: str, pwd_start: int, pwd_lenght: int) -> str:
    extended_seed = seed
    i = 0

    while len(extended_seed) < pwd_start + pwd_lenght:
        extended_seed += extended_seed[i:i+i+1][::-1]
        i += 1

    return extended_seed[pwd_start-1: pwd_start-1+pwd_lenght]


def part2(seed: str, pwd_start: int, pwd_lenght: int) -> str:
    pwd_start += 100_000_000_000_000  # ça fait beaucoup là, non ?
    return ""


FILENAME = "day08s.txt"
# FILENAME = "day08.txt"

seed, pwd_start, pwd_lenght = tuple(line.split(": ")[1].strip() for line in load_file("2026/inputs/", FILENAME))
print(f"{seed=}, {pwd_start=}, {pwd_lenght=}")

print(f"Part 1: {part1(seed, int(pwd_start), int(pwd_lenght))}")
print(f"Part 2: {part2(seed, int(pwd_start), int(pwd_lenght))}")
