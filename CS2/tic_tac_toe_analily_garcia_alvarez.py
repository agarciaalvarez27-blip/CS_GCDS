'''
Name: Analily Garcia Alvarez
Description: Tic Tac Toe Game
Bugs: 
Date: November 3, 2026
Bonuses:
Logs: December 15, 2026 added more documentation

'''
def display_board(board):
    '''
    Description: Displays and returns the board

    Parameters: 
    board(list): a list of lists that include the board modified by the player
    Returns: 
    board(list): a list of lists that the player modifies
    '''
    print(f"   1   2   3\n1  {board[0][0]} | {board[0][1]} | {board[0][2]}\n  -----------\n2  {board[1][0]} | {board[1][1]} | {board[1][2]}\n  -----------\n3  {board[2][0]} | {board[2][1]} | {board[2][2]}")

    return board

def get_player_move(board, player):
    '''
        description: asks the current player (x or o) where they want to position their x or o

        parameters:
        board(list): a list of lists that include the board modified by the players
        player(str): the player, x or o
        returns:
        board(list): modified where the player placed their piece
        except:
        ValueError if the player didn't include an int

    '''
    while True:                                         
        try: 
            player_row = int(input(f"{player} row: "))              #asks the player for the row, converts it to an integer and then stores it in player_row
            player_col = int(input(f"{player} column: "))           #asks the player for the column, converts it to an integer and then stores it in player_col
            if player_row >= 1 and player_row <= 3 and player_col >=1 and player_col <= 3:   #checks if the inputs are within the indicated range
             if board[player_row - 1][player_col - 1] == " ":       #checks if the space is empty and then runs
                board[player_row -1][player_col - 1]= player        #after the space passes the check, it is filled with the player's letter (x or o)
                return
             else:                                                  #if the space does not pass the check
              print("oops! that space is filled. please enter a valid position") #tells the user the space is filled so the user can enter a valid position
            else:                                                   #if the inputs are not within the assigned range
             print("Please enter valid positions")                  #tells the user to enter a valid position
        except ValueError:                                          #if the input is not a number
            print("Please enter numbers only.")                     #tells the user to enter a number



def check_winner(board, player):
    '''
    description:
    Checks if the board has any winner and returns a boolean if it did

    parameters:
    board(list): list of lists that include the board modified by the players
    player(str): the player, x or o

    returns:
    boolean: True if there exists a winner; false if nobody has won yet or at all
    '''

    if board[0][0] == player and board [0][1] == player and board [0][2] == player:     #checks if the player (x or o) won in a specific scenario, in this case, the top row, by checking if each of the spaces in the top row are filled with the letter of the player (x or o)        
        return True                                                                     #returns true if all of the indicated spaces are filled with the letter of the player (x or o)
    elif board[1][0] == player and board [1][1] == player and board [1][2] == player:   #same but with a different scenario; the code goes through every possible winning scenario
        return True 
    elif board[2][0] == player and board [2][1] == player and board [2][2] == player:
        return True
    elif board[0][0] == player and board [1][0] == player and board [2][0] == player:
        return True
    elif board[0][1] == player and board [1][1] == player and board [2][1] == player:
        return True
    elif board[0][2] == player and board [1][2] == player and board [2][2] == player:
        return True
    elif board[0][0] == player and board [1][1] == player and board [2][2] == player:
        return True
    elif board[0][2] == player and board [1][1] == player and board [2][0] == player:
        return True
    else:                                                                               #if no player has won yet or at all
        return False                                                                    #return false



def is_draw(board):
    '''
    description:
    verifies if the game is a drw or not and sends a boolean in return

    parameters:
    board(list): list of list that updates when the user inputs 

    returns:
    Boolean: true or false depending on whether the requirement of the board being full is fulfilled
    
    '''
    counter = 0                                                         #sets the counter to zero when there are no spaces in the board filled
    for row in range(3):                                                #for loop of 3 rows
        for col in range(3):                                            #for loop of 3 columns
            if board[row][col] == "x" or board[row][col] == "o":        #if the indicated space is filled with either x or o
                counter += 1                                            #adds one to the counter


    if counter == 9:                                                    #if the counter is equal to nine
        return True                                                     #returns true, indicates a full board
    else:                                                               # if not
        return False                                                    #returns false, indicates there are still empty spaces on the board
                




def play_game():
    board = [[" ", " ", " "],
             [" ", " ", " "],
             [" ", " ", " "]]
    turn = 1                        #sets the turn to 1
    while True:
     
     if turn in range(1, 10, 2):    #if the turn is odd within the range
            player = "x"            #sets the player to x
     else:                          #if the turn is even
            player = "o"            #sets the player to o

    
     display_board(board)
     print(f"Player {player}, enter your coordinates:")

     get_player_move(board, player) #runs the get_player_move function with the set player (x or o) and stores the result in board
     if check_winner(board, player) == True:
         display_board(board)
         print(f'Congratulations, player {player}, you win! ❀')
         while True: 
          is_restart = input("Would you like to play again? ").lower()
          if is_restart == "yes":
                 board = [[' ', ' ', ' '],
                          [' ', ' ', ' '],
                          [' ', ' ', ' ']]
                 turn = 1
                 break
          elif is_restart == "no":
                 print("bye!")
                 return
          else:
              print("Please enter yes or no.")
         

        
     elif is_draw(board) == True:
         print("It's a draw! ❀")
         while True:
          is_restart = input("Would you like to play again? ").lower()        
          if is_restart == "yes":
                board = [[' ', ' ', ' '],
                         [' ', ' ', ' '],
                         [' ', ' ', ' ']]
                turn = 1
                break
          elif is_restart == "no":
             print("bye!")
             return          
          else:    
             print("Please enter yes or no.")
     else:
             turn += 1
            


play_game()