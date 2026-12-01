def initBoard(player1_board, player2_board):

    print(f'   1   2   3   4   5\na  {player1_board[0][0]} | {player1_board[0][1]} | {player1_board[0][2]} | {player1_board[0][3]} | {player1_board[0][4]}\n  -------------------\nb  {player1_board[1][0]} | {player1_board[1][1]} | {player1_board[1][2]} | {player1_board[1][3]} | {player1_board[1][4]}\n  -------------------\nc  {player1_board[2][0]} | {player1_board[2][1]} | {player1_board[2][2]} | {player1_board[2][3]} | {player1_board[2][4]}\n  -------------------\nd  {player1_board[3][0]} | {player1_board[3][1]} | {player1_board[3][2]} | {player1_board[3][3]} | {player1_board[3][4]}\n  -------------------\ne  {player1_board[4][0]} | {player1_board[4][1]} | {player1_board[4][2]} | {player1_board[4][3]} | {player1_board[4][4]}')
    print(f'   1   2   3   4   5\na  {player2_board[0][0]} | {player2_board[0][1]} | {player2_board[0][2]} | {player2_board[0][3]} | {player2_board[0][4]}\n  -------------------\nb  {player2_board[1][0]} | {player2_board[1][1]} | {player2_board[1][2]} | {player2_board[1][3]} | {player2_board[1][4]}\n  -------------------\nc  {player2_board[2][0]} | {player2_board[2][1]} | {player2_board[2][2]} | {player2_board[2][3]} | {player2_board[2][4]}\n  -------------------\nd  {player2_board[3][0]} | {player2_board[3][1]} | {player2_board[3][2]} | {player2_board[3][3]} | {player2_board[3][4]}\n  -------------------\ne  {player2_board[4][0]} | {player2_board[4][1]} | {player2_board[4][2]} | {player2_board[4][3]} | {player2_board[4][4]}')

def str_to_int():
   alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "Z"]
   for char in alphabet:
      num = alphabet.index(char)
      return num


def placeDots(board, numDots):
   number = 1
   while True:
      place = input(f"Where will you place your dot #{number}? ")
      if place
      number += 1

def main():
 player1_board = [[' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' ']]
 
 player2_board = [[' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' '],
                  [' ', ' ', ' ', ' ', ' ']]
 
 initBoard(player1_board, player2_board)

main()