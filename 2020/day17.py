# 12/17/20

from enum import Enum
from Helpers.AOC import whiteFlag
from Helpers.FileHelper import readFile
from typing import List, Set, Tuple
FILEPATH: str = "2020/Input/day17.txt"

class Status(Enum):
   """
   Cube activity status
   """
   ACTIVE = "#"
   INACTIVE = "."

def create3DActiveSet(strList: List[str]) -> Set[Tuple[int, int, int]]:
   """
   Given a list of string input, returns a set of 3D active conway cubes
   """
   activeSet: Set[Tuple[int, int, int]] = set()

   for y, line in enumerate(strList):
      for x, ch in enumerate(line):
         if ch == Status.ACTIVE.value:
            activeSet.add( (x, y, 0) )
   
   return activeSet

def create4DActiveSet(strList: List[str]) -> Set[Tuple[int, int, int, int]]:
   """
   Given a list of string input, returns a set of 4D active conway cubes
   """
   activeSet: Set[Tuple[int, int, int]] = set()

   for y, line in enumerate(strList):
      for x, ch in enumerate(line):
         if ch == Status.ACTIVE.value:
            activeSet.add( (x, y, 0, 0) )
   
   return activeSet

def countActive3DCubesAfterXCycles(activeSet: Set[Tuple[int, int, int]], cycles: int) -> int:
   """
   Runs X cycles of the process according to the below rules, and outputs num active 3D cubes:
   - If a cube is active and exactly 2 or 3 of its neighbors are also active, the cube remains active.
     Otherwise, the cube becomes inactive.
   - If a cube is inactive but exactly 3 of its neighbors are active, the cube becomes active. Otherwise,
     the cube remains inactive.
   """
   for _ in range(cycles):
      newSet: Set[Tuple[int, int, int]] = activeSet.copy()
      cubesToCheck: Set[Tuple[int, int, int]] = set()
      
      for (x, y, z) in activeSet:
         cubesToCheck.add( (x, y, z) )
         
         for dx in range(-1, 2, 1):
            for dy in range(-1, 2, 1):
               for dz in range(-1, 2, 1):
                  cubesToCheck.add( (x + dx, y + dy, z + dz) )
         
      for (x, y, z) in cubesToCheck:
         numActiveCubes: int = 0
         
         for dx in range(-1, 2, 1):
            for dy in range(-1, 2, 1):
               for dz in range(-1, 2, 1):
                  if dx != 0 or dy != 0 or dz != 0:
                     newX, newY, newZ = x + dx, y + dy, z + dz

                     if (newX, newY, newZ) in activeSet:
                        numActiveCubes += 1
         
         if (x, y, z) in activeSet and numActiveCubes in {2, 3}:
            newSet.add( (x, y, z) )
         
         if (x, y, z) in activeSet and numActiveCubes not in {2, 3}:
            newSet.remove( (x, y, z) )
         
         if (x, y, z) not in activeSet and numActiveCubes == 3:
            newSet.add( (x, y, z) )
      
      activeSet = newSet
   
   return len(activeSet)

def countActive4DCubesAfterXCycles(activeSet: Set[Tuple[int, int, int, int]], cycles: int) -> int:
   """
   Runs X cycles of the process according to the below rules, and outputs num active 4D cubes:
   - If a cube is active and exactly 2 or 3 of its neighbors are also active, the cube remains active.
     Otherwise, the cube becomes inactive.
   - If a cube is inactive but exactly 3 of its neighbors are active, the cube becomes active. Otherwise,
     the cube remains inactive.
   """
   for _ in range(cycles):
      newSet: Set[Tuple[int, int, int, int]] = activeSet.copy()
      cubesToCheck: Set[Tuple[int, int, int, int]] = set()
      
      for (x, y, z, f) in activeSet:
         cubesToCheck.add( (x, y, z, f) )
         
         for dx in range(-1, 2, 1):
            for dy in range(-1, 2, 1):
               for dz in range(-1, 2, 1):
                  for df in range(-1, 2, 1):
                     cubesToCheck.add( (x + dx, y + dy, z + dz, f + df) )
         
      for (x, y, z, f) in cubesToCheck:
         numActiveCubes: int = 0
         
         for dx in range(-1, 2, 1):
            for dy in range(-1, 2, 1):
               for dz in range(-1, 2, 1):
                  for df in range(-1, 2, 1):
                     if dx != 0 or dy != 0 or dz != 0 or df != 0:
                        newX, newY, newZ, newF = x + dx, y + dy, z + dz, f + df

                        if (newX, newY, newZ, newF) in activeSet:
                           numActiveCubes += 1
         
         if (x, y, z, f) in activeSet and numActiveCubes in {2, 3}:
            newSet.add( (x, y, z, f) )
         
         if (x, y, z, f) in activeSet and numActiveCubes not in {2, 3}:
            newSet.remove( (x, y, z, f) )
         
         if (x, y, z, f) not in activeSet and numActiveCubes == 3:
            newSet.add( (x, y, z, f) )
      
      activeSet = newSet
   
   return len(activeSet)

def main():
   # After completing day 24, I decided to give this puzzle another go . . .
   # Again, kudos to Jonathan Paulson for helping me understand how to approach these puzzles,
   # as in day 24.
   inputLines: List[str] = [s.strip() for s in readFile(FILEPATH)]
   
   # Part 1
   active3DSet = create3DActiveSet(inputLines)
   print(f"Part 1 -- Active 3D Cubes after 6 cycles: {countActive3DCubesAfterXCycles(active3DSet, 6)}")

   # Part 2
   active4DSet = create4DActiveSet(inputLines)
   print(f"Part 2 -- Active 4D Cubes after 6 cycles: {countActive4DCubesAfterXCycles(active4DSet, 6)}")

if __name__ == "__main__":
   main()
