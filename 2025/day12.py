from PythonHelpers.FileHelpers import read_lines
from PythonHelpers.PrintSolution import *
import math
from typing import List, Tuple
FILEPATH = "2025/Input/day12.txt"

Dimensions = Tuple[int, int]
Presents = Tuple[int, int, int, int, int, int] # 6 ints
Input = List[Tuple[Dimensions, Presents]]

def part1(input: Input) -> int:
    count = 0
    for dimensions, presents in input:
        dims_area = math.prod(dimensions)
        presents_area = 9*sum(presents)
        if dims_area >= presents_area:
            count += 1
    return count

def main() -> None:
    input: Input = []

    for line in read_lines(FILEPATH):
        if "x" in line:
            first_half, second_half = line.split(":")
            dim: Dimensions = tuple([int(ch) for ch in first_half.split('x') if not ch.isspace()]) # type: ignore
            presents: Presents = tuple([int(ch) for ch in second_half.split() if not ch.isspace()]) # type: ignore
            input.append((dim, presents))
    
    # Watched some YouTube videos since I needed help after a while. Troll problem!
    # Note, since this is last day, no part2.
    PART1(part1, input)
    PART2(lambda: "🎄 Yay another year of AoC 🎄")

if __name__ == "__main__": main()
