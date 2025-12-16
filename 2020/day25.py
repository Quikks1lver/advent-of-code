# 12/25/20

from Helpers.FileHelper import readFile
from typing import List
FILEPATH: str = "2020/Input/day25.txt"

def calculateLoopSize(key: int) -> int:
   val: int = 1
   subjectNumber: int = 7
   numLoops: int = 0

   while val != key:
      val *= subjectNumber
      val %= 20201227
      numLoops += 1
   
   return numLoops

def calculateEncryptionKey(subjectNumber: int, numLoops: int) -> int:
   """
   Calculates encryption key
   """
   val: int = 1

   for _ in range(numLoops):
      val *= subjectNumber
      val %= 20201227
   
   return val

def main():
   inputLines: List[str] = [s.strip() for s in readFile(FILEPATH)]
   cardPublicKey, doorPublicKey = int(inputLines[0]), int(inputLines[1])

   # Part 1
   # This operation takes ~2 minutes, so I ran the code and hand put the values in below
   # cardLoops: int = calculateLoopSize(cardPublicKey)
   # doorLoops: int = calculateLoopSize(doorPublicKey)
   cardLoops: int = 8987376
   doorLoops: int = 14382089
   print(f"Part 1 -- Encryption Key: {calculateEncryptionKey(cardPublicKey, doorLoops)}")

   # No part 2 xD

if __name__ == "__main__":
   main()
