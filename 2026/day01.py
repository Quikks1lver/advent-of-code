from collections import defaultdict
import heapq
from PythonHelpers.FileHelpers import read_lines
from PythonHelpers.PrintSolution import *
from typing import Dict, List, Tuple
FILEPATH = "2026/Input/day01.txt"

def createMapOfNumsToFreq(nums: List[int]) -> Dict[int, int]:
    retval: Dict[int, int] = defaultdict(int)
    for num in nums:
        retval[num] += 1
    return retval

def heapFun(mapping: Dict[int, int], isMaxHeap: bool = True) -> int:
    heap: List[Tuple[int, int]] = []
    for k, v in mapping.items():
        heapq.heappush(
            heap,
            ((-1 if isMaxHeap else 1) * v, k)
        )

    retval = 1
    for _ in range(3):
        retval *= heapq.heappop(heap)[1]
    return retval

def main() -> None:
    nums: List[int] = [int(l) for l in read_lines(FILEPATH)]
    mapping = createMapOfNumsToFreq(nums)
    PART1(heapFun, mapping)
    PART2(heapFun, mapping, False)

if __name__ == "__main__": main()