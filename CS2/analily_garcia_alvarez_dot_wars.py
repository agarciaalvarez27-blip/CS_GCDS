"remember maybe if you do two player you could put a way to make one not see the board and wait until it is the other person viewing the screen to finally do it"



import random

def initBoard(player_board, computer_board):

    print(f'   1   2   3   4   5\na  {player_board[0][0]} | {player_board[0][1]} | {player_board[0][2]} | {player_board[0][3]} | {player_board[0][4]}\n  -------------------\nb  {player_board[1][0]} | {player_board[1][1]} | {player_board[1][2]} | {player_board[1][3]} | {player_board[1][4]}\n  -------------------\nc  {player_board[2][0]} | {player_board[2][1]} | {player_board[2][2]} | {player_board[2][3]} | {player_board[2][4]}\n  -------------------\nd  {player_board[3][0]} | {player_board[3][1]} | {player_board[3][2]} | {player_board[3][3]} | {player_board[3][4]}\n  -------------------\ne  {player_board[4][0]} | {player_board[4][1]} | {player_board[4][2]} | {player_board[4][3]} | {player_board[4][4]}')
    print(f'   1   2   3   4   5\na  {computer_board[0][0]} | {computer_board[0][1]} | {computer_board[0][2]} | {computer_board[0][3]} | {computer_board[0][4]}\n  -------------------\nb  {computer_board[1][0]} | {computer_board[1][1]} | {computer_board[1][2]} | {computer_board[1][3]} | {computer_board[1][4]}\n  -------------------\nc  {computer_board[2][0]} | {computer_board[2][1]} | {computer_board[2][2]} | {computer_board[2][3]} | {computer_board[2][4]}\n  -------------------\nd  {computer_board[3][0]} | {computer_board[3][1]} | {computer_board[3][2]} | {computer_board[3][3]} | {computer_board[3][4]}\n  -------------------\ne  {computer_board[4][0]} | {computer_board[4][1]} | {computer_board[4][2]} | {computer_board[4][3]} | {computer_board[4][4]}')

'''
def str_to_int():
   alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "Z"]
   for char in alphabet:
      num = alphabet.index(char)
      return num
'''
      
def computer_placeDots(computer_board, numDots):
   "place dots at random cells"
   numDots = 4
   while numDots > 0 :
    com_row = random.choice[0:4]
    com_col = random.choice[0:4]
    if computer_board[com_row][com_col] == " ":
      computer_board[com_row][com_col] == "🚢"
    #else:
     #rechoose 
   numDots -= 1

def player_placeDots(player_board, numDots):
   numDots == 4
   while numDots > 0:
    player_row = input("Enter row (a-e) for ship placement: ") #make into integers
    player_col = input("Enter column (1-5) for ship placement: ")
    if player_board[player_row][player_col - 1] == " ":
      player_board[player_row][player_col - 1] == "🚢"
    else:
       print("Please enter a valid space")
    print(f"You have {numDots - 1} dots left to place")
   numDots -= 1


'''def placeDots(board, numDots, playerboard):
   number = 1
   while True:
      place_row = input(f"Which row will you place your dot #{number} on? ")
      place_col = input(f'Which column will you place your dot #{number}on?')
      if playerboard[place_row][place_col] == " ":
         playerboard[place_row][place_col] == numDots
      number += 1
'''      
'''
def isValidCell(row, col, size, board):
   "true if the coordinates exist"
   if board[row][col] in board:
      return True
   else:
      return False
'''
'''
def printBoard(board, revealDots):
   "Shows everything from hits to misses to blanks."
   "Set reveal dots to true to show the answer at game end or while debugging."
   for i in board:
      if i == " ":
         return "empty"
      elif i == "hit":
         return "hit"
      elif i == "miss":
         return "miss"
'''

def printStatus(turnsLeft, dotsLeft):
   'shows turns remaining and dots still hidden'
   turns = 20
   for turn in turns:
     turnsLeft == turnsLeft -= turn
     return turnsLeft

   dotsLeft == 4
   while dotsLeft >= 0:
      dotsLeft -= 1
      return dotsLeft

def computer_getShot(row, col, player_board):
   turns = 10
   while turns > 0:
    row == random.choice[0:4]
    col == random.choice[0:4]
    if player_board[row][col] == " ":
       player_board[row][col] == "X"
    elif player_board[row][col] == "🚢":
      player_board[row][col] == "💥"
   turns -= 1
      #figure out how to make the computer go again
      #incorporate the turns


def getShot(row, col, computer_board):
   "asks player for coordinates and keeps asking until they enter a valid cell thats on the board and that isnt already shot"
   row == input(f"Which row will you attack?(a-e): ")
   col == input(f'Which column will you attack?(1-5): ')
   if computer_board[row][col] == " ":
      computer_board[row][col] == "X"
      print("you missed!")
   elif computer_board[row][col] == "🚢":
      computer_board[row][col] == "💥"
      print("you hit a ship!")
      #figure out how to let the user go again


def fireShot(board, row, col):
   "updates the board and returns the result if hit or miss"
   board[row][col] == "💥"

def reportResult(result):
   "tells player what happened"
   if result == "💥":
      return "hit"
   else:
      return "miss"

def countDotsLeft(board):
   "counts dots not yet hit"


def isGameOver(turnsLeft, dotsLeft):
   ""

def main():
 turn = 20
 player_board = [[' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' ']]
 
 computer_board = [[' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' ']]
 
 initBoard(player_board, computer_board)

main()