from collections import Counter
from PythonHelpers.FileHelpers import read_lines
from PythonHelpers.PrintSolution import *
from typing import List
FILEPATH = "2026/Input/day02.txt"

COLORS = 'roygbv'

def part1(inputStr: str) -> int:
    currPos = 0
    total = 0

    for ch in inputStr:
        if ch == COLORS[currPos]:
            total += 6
            continue
        while ch != COLORS[currPos]:
            total += 1
            currPos += 1
            currPos %= len(COLORS)

    return total

def part2(inputStr: str) -> int:
    total = 0

    sequence: List[str] = ['r', 'v', 'b', 'g', 'y', 'o']
    charCounts = Counter(inputStr)

    currChar = 'r'

    while len(charCounts) > 0:        
        # First check if we have the same letter.
        if currChar in charCounts:
            numOccurrences = charCounts[currChar]
            total += (6 * numOccurrences)
            del charCounts[currChar]
            continue

        # Next best thing is next desired index.
        desiredChar = ''
        increment = 1
        while desiredChar not in charCounts:
            currCharIndex = sequence.index(currChar)
            desiredChar = sequence[(currCharIndex + increment) % len(sequence)]
            increment += 1

        if desiredChar in charCounts:
            charCounts[desiredChar] -= 1

            # Now determine how many we add to total.
            currPos = COLORS.index(currChar)
            while currChar != desiredChar:
                total += 1
                currPos += 1
                currPos %= len(COLORS)
                currChar = COLORS[currPos]

    return total

def main() -> None:
    inputStr: str = read_lines(FILEPATH)[0]
    PART1(part1, inputStr)
    PART2(part2, inputStr)

if __name__ == "__main__": main()