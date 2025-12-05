from collections import Counter
from pathlib import Path
from typing import Annotated

import typer
from rich import print


def read_list_from_file(filename: Path) -> list[str]:
    turns: list[str] = []

    with filename.open() as f:
        for line in f:
            turns.append(line)

    return turns


def rotate(dial_position: int, direction: str, degree: int) -> int:
    match direction:
        case "L":
            print(f"Rotating dial LEFT by {degree} degree(s)")
            dial_position = dial_position - degree
        case "R":
            print(f"Rotating dial RIGHT by {degree} degree(s)")
            dial_position = dial_position + degree
        case _:
            print(f"Invalid direction ({direction}). No rotation performed.")
            return dial_position

    # Overflow the dial, if required
    while not 0 <= dial_position < 100:
        if dial_position > 99:
            dial_position = dial_position - 100
        elif dial_position < 0:
            dial_position = dial_position + 100

    return dial_position


app: typer.Typer = typer.Typer(context_settings={"help_option_names": ["-h", "--help"]})


@app.command()
def main(
    input_file: Annotated[
        Path, typer.Argument(help="Input file with turn instructions")
    ],
    dial_position: Annotated[
        int, typer.Option("-p", "--position", help="Initial dial position")
    ] = 50,
) -> None:
    turns: list[str] = read_list_from_file(input_file)
    """
    turns = [
        "L68",
        "L30",
        "R48",
        "L5",
        "R60",
        "L55",
        "L1",
        "L99",
        "R14",
        "L82",
    ]
    """

    print()
    print(f"Initial dial position: {dial_position}")
    print()
    dial_position_counter: Counter = Counter()

    for turn in turns:
        direction, degree = turn[:1], turn[1:]
        dial_position = rotate(dial_position, direction, int(degree))
        print(f"New dial position: {dial_position}")
        dial_position_counter[dial_position] += 1

    print()
    print("Counter Results:")
    print(dial_position_counter)
    print()

    print(f"Number of times the dial landed at 0: {dial_position_counter[0]}")
    print()

    return None


if __name__ == "__main__":
    app()
