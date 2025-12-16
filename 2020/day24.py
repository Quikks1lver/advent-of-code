# 12/24/20

from enum import Enum
from Helpers.FileHelper import readFile
from typing import Dict, List, Set, Tuple
FILEPATH: str = "2020/Input/day24.txt"

class HexDirections(Enum):
   """
   6 hexagonal directions
   """
   E = "e"
   W = "w"
   NW = "nw"
   NE = "ne"
   SW = "sw"
   SE = "se"

def tokenizeHexString(s: str) -> Tuple[int, int, int]:
   """
   Turns a string into a token
   """
   
   # to create hexagonal "points", I consulted this website which taught me how to translate hexagonal
   # directions to a simple x, y, z coordinate scheme: https://www.redblobgames.com/grids/hexagons/
   x, y, z = 0, 0, 0
   
   i = 0
   while i < len(s):
      if s[i] == HexDirections.E.value:
         x += 1
         y -= 1
         i += 1
      elif s[i] == HexDirections.W.value:
         x -= 1
         y += 1
         i += 1
      elif s[i:i+2] == HexDirections.NE.value:
         x += 1
         z -= 1
         i += 2
      elif s[i:i+2] == HexDirections.NW.value:
         y += 1
         z -= 1
         i += 2
      elif s[i:i+2] == HexDirections.SE.value:
         y -= 1
         z += 1
         i += 2
      else: # SW
         x -= 1
         z += 1
         i += 2
   
   return (x, y, z)

def createBlackTilesSet(tiles: List[Tuple[int, int, int]]) -> Set[Tuple[int, int, int]]:
   """
   Creates a set of black tiles
   """
   blackTiles: Set[Tuple[int, int, int]] = set()

   for (x, y, z) in tiles:
      if (x, y, z) in blackTiles:
         blackTiles.remove( (x, y, z) )
      else:
         blackTiles.add( (x, y, z) )
   
   return blackTiles

def flipTiles(blackTiles: Set[Tuple[int, int, int]], numDays: int) -> Set[Tuple[int, int, int]]:
   """
   Takes in a set of black tiles map and flips them, according to these rules:
   - Any black tile with zero or more than 2 black tiles immediately adjacent to it is flipped to white.
   - Any white tile with exactly 2 black tiles immediately adjacent to it is flipped to black.
   """
   #                                         East       West      Northeast   Northwest   Southeast   Southwest
   moves: List[Tuple[int, int, int]] = [ (1, -1, 0), (-1, 1, 0), (1, 0, -1), (0, 1, -1), (0, -1, 1), (-1, 0, 1) ]
   newSet: Set[Tuple[int, int, int]] = set()
   tilesToCheck: Set[Tuple[int, int, int]] = set()

   for i in range(numDays):
      newSet = blackTiles.copy()
      
      # Check all tiles around a black tile, including the black tile itself
      for (x, y, z) in blackTiles:
         tilesToCheck.add( (x, y, z) )

         for (dx, dy, dz) in moves:
            tilesToCheck.add( (x + dx, y + dy, z + dz) )
      
      for (x, y, z) in tilesToCheck:
         numBlackTiles: int = 0

         for (dx, dy, dz) in moves:
            if (x + dx, y + dy, z + dz) in blackTiles:
               numBlackTiles += 1

         if (x, y, z) in blackTiles and (numBlackTiles == 0 or numBlackTiles > 2):
            newSet.remove( (x, y, z) )
         if (x, y, z) not in blackTiles and numBlackTiles == 2:
            newSet.add( (x, y, z) )
      
      blackTiles = newSet
   
   return blackTiles

def main():
   inputLines: List[str] = [s.strip() for s in readFile(FILEPATH)]   
   tiles: List[Tuple[int, int, int]] = [tokenizeHexString(line) for line in inputLines]

   # Part 1
   blackTiles = createBlackTilesSet(tiles)
   print(f"Part 1 -- Number of black tiles: {len(blackTiles)}")

   # Part 2
   # I was very close to the solution on my 2nd attempt, and this YouTube video gave me the
   # push I needed: https://www.youtube.com/watch?v=xNv7d2crKoc; thanks to Jonathan Paulson!
   blackTiles = flipTiles(blackTiles, 100)
   print(f"Part 2 -- Number of black tiles after 100 days of art exhibition: {len(blackTiles)}")

if __name__ == "__main__":
   main()
