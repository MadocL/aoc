from typing import Any
from rich.console import Console


def line_by_line_print(inputs: list[Any]) -> None:
    for line in inputs:
        print(line)


def matrix_print(inputs: list[list], char_to_reverse: list[tuple[int, int]]=[]) -> None:
    console = Console()
    for i in range(len(inputs)):
        for j in range(len(inputs[0])):
            if (i, j) in char_to_reverse:
                console.print(inputs[i][j], end="", style="reverse")
            else:
                print(inputs[i][j], end="")
        print("")
    print("")
