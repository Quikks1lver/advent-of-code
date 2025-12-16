# 12/9/20

from Helpers.FileHelper import readFile
from typing import List
FILEPATH: str = "2020/Input/day09.txt"

def canTwoSum(numsList: List[int], target: int) -> bool:
   """
   If two numbers in the list can add to target, return True, else, False
   """
   for x in numsList:
      targetNum = target - x
      if targetNum in numsList:
         return True
   return False

def findOddball(numsList: List[int], preambleLength: int) -> int:
   """
   Finds the first number in the list which cannot be found by summing the
   previous n numbers, where n is preambleLength
   """
   preambleList: List[int] = numsList[0:preambleLength]
   listLength: int = len(numsList)
   success: bool = False

   for i in range(preambleLength, listLength, 1):
      if i != preambleLength:
         preambleList.pop(0)
         preambleList.append(numsList[i - 1])
      
      possibleOddball: int = numsList[i]

      if not canTwoSum(preambleList, possibleOddball):
         return possibleOddball

def findEncryptionWeakness(numsList: List[int], oddball: int) -> int:
   """
   Finds a contiguous set of numbers that add to oddball, and returns
   the sum of this list's largest and smallest values
   """
   encryptionList: List[int] = []
   length: int = len(numsList)
   curSum: int = 0
   success: bool = False

   for i in range(length):
      encryptionList.clear()
      encryptionList = []
      encryptionList.append(numsList[i])
      curSum = numsList[i]

      for j in range(i + 1, length, 1):
         curSum += numsList[j]
         encryptionList.append(numsList[j])
         
         if curSum == oddball:
            success = True
            break
      
      if success:
         break
   
   encryptionList.sort()
   return encryptionList[-1] + encryptionList[0]


def main():
   numsList: List[int] = [int(s.strip()) for s in readFile(FILEPATH)]

   # Part 1
   oddball: int = findOddball(numsList, 25)
   print(f"Part 1 -- Oddball: {oddball}")

   # Part 2
   weakness: int = findEncryptionWeakness(numsList, oddball)
   print(f"Part 2 -- Encryption Weakness: {weakness}")

if __name__ == "__main__":
   main()
