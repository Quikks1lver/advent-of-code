# 12/19/20

from Helpers.AOC import whiteFlag
from Helpers.FileHelper import readFile
from typing import Dict, List
FILEPATH: str = "2020/Input/day19.txt"

def constructRulesMap(rawRules: List[int]) -> Dict[int, List[int]]:
   """
   Constructs a dict/map from raw rules
   """
   # To be continued . . .

def isValidString(rulesMap: Dict[int, List[int]], startProduction: int, message: str) -> bool:
   """
   Performs a reverse derivation to see if the message is valid in the grammar, from starting production
   """
   # To be continued . . .

def main():
   fullInput: List[str] = readFile(FILEPATH)
   
   rules: List[str] = [s.strip() for s in fullInput[0 : fullInput.index("\n")]]
   messages: List[str] = [s.strip() for s in fullInput[fullInput.index("\n") + 1:]]

   # Part 1
   whiteFlag(1, "Num valid strings", "12/19")
   
   # Part 2
   whiteFlag(2, "?", "12/19")

if __name__ == "__main__":
   main()
