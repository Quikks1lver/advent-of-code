# 12/2/20

from Helpers.FileHelper import readFile
FILEPATH: str = "2020/Input/day02.txt"

def componentizePassword(password: str) -> (int, int, str, str):
   """
   Takes a password and converts it into its components (lowerBound, upperBound, targetLetter, password)
   """

   pieces: list = password.rstrip().split(" ")
   bounds: list = pieces[0].split("-")
   targetLetter: str = pieces[1].rstrip(":")
   
   return int(bounds[0]), int(bounds[1]), targetLetter, pieces[-1]

def isValidPasswordPartOne(lowerBound: int, upperBound: int, targetLetter: str, password: str) -> int:
   """
   Takes a password and returns 1 if valid, 0 otherwise. First part of the puzzle
   """

   validSoFar: bool = True
   letterCount: int = 0
   
   for char in password:
      if char == targetLetter:
         letterCount += 1
      if letterCount > upperBound:
         validSoFar = False
         break
   
   return 1 if validSoFar and letterCount >= lowerBound else 0

def isValidPasswordPartTwo(firstIndex: int, secondIndex: int, targetLetter: str, password: str) -> int:
   """
   Takes a password and returns 1 if valid, 0 otherwise. Second part of the puzzle
   """
   bool1: bool = password[firstIndex - 1] == targetLetter
   bool2: bool = password[secondIndex - 1] == targetLetter
   return 1 if bool1 ^ bool2 else 0


def main():
   lines: list = readFile(FILEPATH)
   validPasswordsOne: int = 0
   validPasswordsTwo: int = 0

   for line in lines:
      lower, upper, target, password = componentizePassword(line)
      validPasswordsOne += isValidPasswordPartOne(lower, upper, target, password)
      validPasswordsTwo += isValidPasswordPartTwo(lower, upper, target, password)
   
   print(f"Number of valid passwords for part 1: {validPasswordsOne}")
   print(f"Number of valid passwords for part 2: {validPasswordsTwo}")

if __name__ == "__main__":
    main()
