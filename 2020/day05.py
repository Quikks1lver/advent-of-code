# 12/5/20

from Helpers.Binary import convertBinaryToDecimal
from Helpers.FileHelper import readFile
from typing import List
FILEPATH: str = "2020/Input/day05.txt"

def createTicketList(filename:str) -> List[str]:
   """
   Returns a list of tickets from a file
   """
   return [line.strip() for line in readFile(filename)]

def calculateTicketID(ticket: str) -> int:
   """
   Calculates ID for a ticket
   """
   ticket = ticket.replace("B", "1").replace("F", "0").replace("R", "1").replace("L", "0")

   row: int = convertBinaryToDecimal(ticket[0:7])
   col: int = convertBinaryToDecimal(ticket[7:])

   return (row * 8) + col

def findHighestTicket(ticketList: List[str]) -> int:
   """
   Finds and returns the ticket which has the highest seat ID. Part 1
   """
   max: int = 0
   
   for ticket in ticketList:
      tempID = calculateTicketID(ticket)

      if tempID > max:
         max = tempID
   
   print(f"Max ID: {max}")
   return max

def findMissingTicket(ticketList: List[str]) -> int:
   """
   Finds the missing ticket ID from the list. Part 2
   """
   ticketIDList: List[int] = [calculateTicketID(t) for t in ticketList]
   ticketIDList.sort()
   target: int = 0

   for i in range(len(ticketIDList) - 1):
      if ticketIDList[i + 1] != ticketIDList[i] + 1:
         target = ticketIDList[i] + 1
         break

   print(f"Your ticket, the missing one, has ID: {target}")
   return target

def main():
   ticketList: List[str] = createTicketList(FILEPATH)
   
   # Part 1
   findHighestTicket(ticketList)

   # Part 2
   findMissingTicket(ticketList)

if __name__ == "__main__":
   main()
