# 12/11/20

from Helpers.FileHelper import readFile
from typing import List, Tuple, Union
FILEPATH: str = "2020/Input/day11.txt"

# constants
EMPTY: str = "L"
FLOOR: str = "."
OCCUPIED: str = "#"

class SeatChange:
   """
   Represents a changed seat
   """
   def __init__(self, row: int, col: int, newState: str):
      self.row = row
      self.col = col
      self.newState = newState

def isOutOfBounds(row: int, col: int, rowBound: int, colBound: int) -> bool:
   """
   Checks if a row and col are out of bounds for a double array
   """
   if row < 0 or row >= rowBound or col < 0 or col >= colBound:
      return True
   return False

def determineSeatChanges(seats: List[str], row: int, col: int, rowBound: int, colBound: int, changeTolerance: int) -> (Union[None, SeatChange]):
   """
   Changes seat's state in place, returns a SeatChange object if necessary
   """
   occupied: bool = True if seats[row][col] == OCCUPIED else False
   numOccupiedSeats: int = 0
   tempRow, tempCol = 0, 0

   if seats[row][col] == FLOOR:
      return None
   
   states: Tuple[Tuple[int]] = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))

   for state in states:
      tempRow, tempCol = state[0] + row, state[1] + col
      if not isOutOfBounds(tempRow, tempCol, rowBound, colBound):
         if seats[tempRow][tempCol] == OCCUPIED:
            numOccupiedSeats += 1
         if occupied and numOccupiedSeats >= changeTolerance:
            change: SeatChange = SeatChange(row, col, EMPTY)
            return change
   
   if numOccupiedSeats == 0 and not occupied:
      change: SeatChange = SeatChange(row, col, OCCUPIED)
      return change
   else:
      return None

# A wacky function name, I know. Tis for fun =)
def determineSeatChangesAsFarAsTheEyeCanSee(seats: List[str], row: int, col: int, rowBound: int, colBound: int, changeTolerance: int) -> (Union[None, SeatChange]):
   """
   Changes seat's state in place, with more enhanced rules, returns a SeatChange object if necessary
   """
   occupied: bool = True if seats[row][col] == OCCUPIED else False
   numOccupiedSeats: int = 0
   tempRow, tempCol = 0, 0

   if seats[row][col] == FLOOR:
      return None
   
   states: Tuple[Tuple[int]] = ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))

   for state in states:
      tempRow, tempCol = state[0] + row, state[1] + col
      firstFlag = True

      while not isOutOfBounds(tempRow, tempCol, rowBound, colBound):
         if not firstFlag:
            tempRow, tempCol = tempRow + state[0], tempCol + state[1]
         firstFlag = False

         if isOutOfBounds(tempRow, tempCol, rowBound, colBound):
            break
         if seats[tempRow][tempCol] == EMPTY:
            break
         if seats[tempRow][tempCol] == OCCUPIED:
            numOccupiedSeats += 1
            break
      
   if occupied and numOccupiedSeats >= changeTolerance:
      change: SeatChange = SeatChange(row, col, EMPTY)
      return change
   elif numOccupiedSeats == 0 and not occupied:
      change: SeatChange = SeatChange(row, col, OCCUPIED)
      return change
   else:
      return None

def countOccupiedSeats(seats: List[str], rowBound, colBound) -> int:
   """
   Counts number of occupied seats
   """
   numSeats: int = 0
   for i in range(0, rowBound):
      for j in range(0, colBound):
         if seats[i][j] == OCCUPIED:
            numSeats += 1
   return numSeats

def runUntilNoChange(seats: List[str], threshold: int, asFarAsTheEyeCanSee: bool) -> int:
   """
   Runs seat changing algorithm until equilibrium
   """
   flag: bool = True
   tempChange: Union[SeatChange, None] = None
   rowBound: int = len(seats)
   colBound: int = len(seats[0])

   seats = seats.copy()

   while flag:
      flag = False
      newSeats = []
      
      for i in range(0, rowBound):
         newSeatLine = ""
         
         for j in range(0, colBound):
            tempChange = None
            
            if asFarAsTheEyeCanSee:
               tempChange = determineSeatChangesAsFarAsTheEyeCanSee(seats, i, j, rowBound, colBound, threshold)
            else:
               tempChange = determineSeatChanges(seats, i, j, rowBound, colBound, threshold)

            if tempChange == None:
               newSeatLine += seats[i][j]
            else:
               newSeatLine += tempChange.newState
               flag = True
         
         newSeats.append(newSeatLine)

      seats.clear()
      seats = newSeats
   
   return countOccupiedSeats(seats, rowBound, colBound)

def main():
   seats: List[str] = [line.strip() for line in readFile(FILEPATH)]
   
   # Part 1
   print(f"Part 1 -- Numseats: {runUntilNoChange(seats, 4, False)}")
   
   # Part 2
   print(f"Part 2 -- Numseats: {runUntilNoChange(seats, 5, True)}")

if __name__ == "__main__":
   main()
