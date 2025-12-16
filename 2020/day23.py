# 12/23/20

from Helpers.FileHelper import readFile
from typing import Any, List, Set, Union
FILEPATH: str = "2020/Input/day23.txt"

class Cups:
   """
   Representing a game of cups
   """
   def __init__(self, cups: str):
      self.nums: List[int] = [int(ch) for ch in cups]
   
   def replaceCups(self, cupsList: List[int]) -> None:
      """
      Replaces cups/nums with the parameter
      """
      self.nums.clear()
      self.nums = cupsList
   
   def getLength(self) -> int:
      """
      Expedites getting length of nums
      """
      return len(self.nums)
   
   def addNums(self, index: int, nums: List[int]) -> None:
      """
      Adds numbers to the specified index in the nums list
      """
      if index < 0 or index > self.getLength():
         raise Exception("Invalid insertion index in addNums()")
      
      for i in range(len(nums) - 1, -1, -1):
         self.nums.insert(index, nums[i])
   
   def move(self, roundNum: int) -> None:
      """
      Simulates moves for x rounds. Modifies game's numbers list in place
      """
      if roundNum <= 0:
         print(f"Moving {roundNum} round(s) -> invalid")
         return
      
      currentIndex, currentNum = 0, 0
      destinationIndex, destinationNum = 0, 0
      numsSet: Set[int] = set(self.nums)
      pickedUpCups: List[int] = []
      first: bool = True
      
      for i in range(1, roundNum + 1, 1):         
         if not first:
            currentIndex = (self.nums.index(currentNum) + 1) % self.getLength()
         first = False
         currentNum = self.nums[currentIndex]
         pickedUpCups.clear()
         curNumsSet: Set[int] = numsSet.copy()

         for j in range(1, 4, 1):
            popIndex: int = (currentIndex + 1) % self.getLength()
            if currentIndex >= self.getLength():
               popIndex = 0

            temp: int = self.nums.pop(popIndex)
            curNumsSet.remove(temp)
            pickedUpCups.append(temp)
         
         destinationNum = currentNum - 1
         while destinationNum not in curNumsSet:
            destinationNum -= 1
            if destinationNum < min(curNumsSet):
               destinationNum = max(curNumsSet)
               break    
         
         destinationIndex = (self.nums.index(destinationNum) + 1) % self.getLength()
         self.addNums(destinationIndex, pickedUpCups)
   
   def stringify(self, x: int) -> str:
      """
      Create a string from the specified number in the list to the end.
      If the number is not there, simply stringifies what is currently in the list
      """
      s: str = ""
      index: int = 0
      
      try:
         index: int = self.nums.index(x)
      except:
         pass
      
      count: int = 0
      while count < self.getLength():
         s += str(self.nums[index])
         index = (index + 1) % self.getLength()
         count += 1

      return s
   
   def getTwoAfterX(self, x: int) -> (int, int):
      """
      Finds two cups after cup X, if they exist
      """
      try:
         index: int = self.nums.index(x)
      except:
         print(f"Invalid X in getTwoAfterX()")
         return None, None
      
      return self.nums[index + 1], self.nums[index + 2]

   def __repr__(self):
      return f"Cups game config: __{self.nums}__"

def main():
   inputLine: str = readFile(FILEPATH)[0]
   game: Cups = Cups(inputLine)
   
   # Part 1
   game.move(100)
   print(f"Part 1 -- Cups order after cup #1: {game.stringify(1)[1:]}")

   # Part 2
   # This algorithm is sound, but it takes a LONG TIME . . .
   # Thus, I wasn't able to get the answer in reasonable time. I will find a way to speed it up.
   millionCups: List[int] = []
   for ch in inputLine:
      millionCups.append(int(ch))
   for i in range(len(millionCups) + 1, 1000001, 1):
      millionCups.append(i)
   
   game.replaceCups(millionCups)
   # game.move(10000000)
   print(f"Part 2 -- 2 cups after cup #1: {game.getTwoAfterX(1)} <- this is wrong (my current algo takes too long)")

if __name__ == "__main__":
   main()
