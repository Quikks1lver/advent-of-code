# 12/3/20

from Helpers.FileHelper import readFile
from typing import List
FILEPATH: str = "2020/Input/day03.txt"

def buildMountain(filename: str) -> List[str]:
   """
   Constructs the mountain based on file input
   """
   return [line.strip() for line in readFile(filename)]

def countTreesOnMountainDescent(mountain: List[str], dx: int, dy: int) -> int:
   """
   Counts the number of trees hit while descending the mountain, based on dx/dy "slope"
   """
   rowIndex, colIndex = 0, 0
   rowEnd = len(mountain)
   colLength = len(mountain[0])
   TREE: str = "#"
   treeCount: int = 0

   while rowIndex < rowEnd:
      if mountain[rowIndex][colIndex % colLength] == TREE:
         treeCount += 1

      colIndex += dy
      rowIndex += dx
   
   print(f"You will run into {treeCount} trees.")
   return treeCount
   
def main():
   mountain: List[str] = buildMountain(FILEPATH)

   # part 1
   countTreesOnMountainDescent(mountain, 1, 3)

   # part 2
   slopes: List[List[int]] = [[1, 1], [1, 3], [1, 5], [1, 7], [2, 1]]
   productOfTrees: int = 1
   for slope in slopes:
      productOfTrees *= countTreesOnMountainDescent(mountain, slope[0], slope[1])

   print(f"\nProduct of trees: {productOfTrees}")

if __name__ == "__main__":
    main()
