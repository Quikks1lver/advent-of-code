# 12/22/20

from Helpers.FileHelper import readFileWithEmptyLineBreaks
from typing import List, Union, Set
FILEPATH: str = "2020/Input/day22.txt"

class Player:
   """
   Player of the game Combat
   """
   def __init__(self, name: str, deck: List[int]):
      self.name = name
      self.deck = deck.copy()
   
   def throwDownCard(self) -> int:
      """
      Returns first card in deck and removes card from top of hand
      """
      return self.deck.pop(0)
   
   def wonHand(self, cards: List[int]) -> None:
      """
      Adds cards to back of deck
      """
      for c in cards:
         self.deck.append(c)
   
   def calculateScore(self) -> int:
      """
      Calculates a player's score
      """
      count, score = 1, 0
      for i in range(len(self.deck) - 1, -1, -1):
         score += self.deck[i] * count
         count += 1
      return score

   def __repr__(self):
      return f"{self.name} -- {self.deck}"

def splitDecks(inputLines: List[str]) -> (List[int], List[int]):
   """
   Splits decks up into player 1 and player 2
   """
   deckOne: List[int] = [int(s.strip()) for s in inputLines[0][inputLines[0].index(":") + 2:].split("\n")]
   deckTwo: List[int] = [int(s.strip()) for s in inputLines[1][inputLines[1].index(":") + 2:].split("\n")]
   return deckOne, deckTwo

def determineWinner(playerOne: Player, playerTwo: Player, numRounds: int, printWinner: bool) -> Union[None, Player]:
   """
   Determines winner after a game of Combat (or none if unfinished game) and prints winner, if wanted
   """
   # game is not over
   if len(playerOne.deck) != 0 and len(playerTwo.deck) != 0:
      return None

   winner: Player = playerOne if len(playerOne.deck) != 0 else playerTwo
   if printWinner:
      print(f"After {numRounds} rounds, winner is: {winner}")
   
   return winner

def playCombat(playerOne: Player, playerTwo: Player, printWinner: bool) -> int:
   """
   Plays the game of combat and optionally prints which player wins; returns an int representing who won (1|2)
   WARNING: mutates decks
   """
   numRounds: int = 0

   while len(playerOne.deck) != 0 and len(playerTwo.deck) != 0:
      wonCards: List[int] = []
      numOne = playerOne.throwDownCard()
      numTwo = playerTwo.throwDownCard()
      wonCards.append(numOne)
      wonCards.append(numTwo)
      wonCards.sort(reverse=True)

      if numOne > numTwo:
         playerOne.wonHand(wonCards)
      else:
         playerTwo.wonHand(wonCards)
      
      numRounds += 1

   winner = determineWinner(playerOne, playerTwo, numRounds, printWinner)
   retVal: int = 1 if winner == playerOne else 2
   return retVal

def shouldRecurse(playerOne: Player, playerTwo: Player, cardOne: int, cardTwo: int) -> bool:
   """
   Determines whether the recursive combat game should recurse or not
   """
   if len(playerOne.deck) >= cardOne and len(playerTwo.deck) >= cardTwo:
      return True
   return False

def playRecursiveCombat(playerOne: Player, playerTwo: Player, printWinner: bool) -> int:
   """
   Plays the game of RECURSIVE combat and optionally prints which player wins; returns an int
   representing who won (1|2). WARNING: mutates decks
   """
   numRounds: int = 0
   prevDecks: Set[str] = set()

   while len(playerOne.deck) > 0 and len(playerTwo.deck) > 0:
      # prevents infinite recursion
      setVal: str = str(playerOne.deck) + str(playerTwo.deck)
      if setVal in prevDecks:
         return 1
      prevDecks.add(setVal)
   
      wonCards: List[int] = []
      numOne = playerOne.throwDownCard()
      numTwo = playerTwo.throwDownCard()

      # recurse
      if shouldRecurse(playerOne, playerTwo, numOne, numTwo):
         tempPlayerOne: Player = Player(f"one, recursive", playerOne.deck[0 : numOne])
         tempPlayerTwo: Player = Player(f"two, recursive", playerTwo.deck[0 : numTwo])

         recursiveRoundWinner = playRecursiveCombat(tempPlayerOne, tempPlayerTwo, printWinner)

         if recursiveRoundWinner == 1:
            wonCards.append(numOne)
            wonCards.append(numTwo)
            playerOne.wonHand(wonCards)
         else:
            wonCards.append(numTwo)
            wonCards.append(numOne)
            playerTwo.wonHand(wonCards)
               
      # don't recurse
      else:
         wonCards.append(numOne)
         wonCards.append(numTwo)
         wonCards.sort(reverse=True)

         if numOne > numTwo:
            playerOne.wonHand(wonCards)
         else:
            playerTwo.wonHand(wonCards)
      
      numRounds += 1

   winner = determineWinner(playerOne, playerTwo, numRounds, printWinner)
   retVal: int = 1 if winner == playerOne else 2
   return retVal

def main():
   inputLines: List[str] = readFileWithEmptyLineBreaks(FILEPATH)
   
   deckOne, deckTwo = splitDecks(inputLines)
   
   # Part 1
   playerOne, playerTwo = Player("one", deckOne), Player("two", deckTwo)
   winner = playCombat(playerOne, playerTwo, False)
   winningScore = playerOne.calculateScore() if winner == 1 else playerTwo.calculateScore()
   print(f"Part 1 -- Player {winner}'s Winning Score (normal combat): {winningScore}")

   # Part 2
   playerOne, playerTwo = Player("one", deckOne), Player("two", deckTwo) # resets players
   print("... takes ~5-15 seconds due to recursion (at least on my system)")
   winner = playRecursiveCombat(playerOne, playerTwo, False)
   winningScore = playerOne.calculateScore() if winner == 1 else playerTwo.calculateScore()
   print(f"Part 2 -- Player {winner}'s Winning Score (recursive combat): {winningScore}")

if __name__ == "__main__":
   main()
