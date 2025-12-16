# 12/1/20

from Helpers.FileHelper import readFile
import sys

FILEPATH: str = "2020/Input/day01.txt"
MORE_OUTPUT: bool = False

def populateDictWithNumbers(filename: str) -> dict:
   """
   Opens a file consisting of numbers and populates and returns a dictionary/hash set containing them
   """

   numsDict: dict = {}

   try:
      numsList: list = readFile(filename)
      
      for num in numsList:
         key = int(num)
         numsDict.setdefault(key, 1)
      
      return numsDict
   except:
      raise Exception(f"Could not load file at {filename}")

def findSumOperands(numsDict: dict, targetNum: int) -> (int, int):
   """
   Given a dictionary of integers and a target, finds which integers sum to the given number
   and returns these two integers. If no such integers sum to the given number,
   return maximum possible integer
   """
   
   # input validation   
   if numsDict == None:
      return sys.maxsize, sys.maxsize
   
   for key in numsDict.keys():
      if targetNum - key in numsDict:
         if MORE_OUTPUT:
            print(f"{key} and {targetNum - key}")
         return key, targetNum - key

   # Failure: return maxsize
   return sys.maxsize, sys.maxsize

def findThreeOperands(numsDict: dict, targetNum: int) -> (int, int, int):
   """
   Similar to findSumOperands, given a dictionary of integers and a target, finds which 3
   integers sum to the given number. If no such integers sum to the given number,
   return maximum possible integer
   """

   # input validation
   if numsDict == None:
      return sys.maxsize, sys.maxsize, sys.maxsize
   
   for op1 in numsDict.keys():
      firstTarget = targetNum - op1
      op2, op3 = findSumOperands(numsDict, firstTarget)
      if op2 != sys.maxsize and op3 != sys.maxsize:
         return op1, op2, op3

   return sys.maxsize, sys.maxsize, sys.maxsize

""" Call the functions! """
numsDict: dict = populateDictWithNumbers(FILEPATH)
# Find part one answers
print(f"Part one operands: {findSumOperands(numsDict, 2020)}")
# Find part two answers
print(f"Part two operands: {findThreeOperands(numsDict, 2020)}")
