""""
┌───────────────────────────────────────────────────────────────────────────┐
│                            Flower Box                                     │
├───────────────────────────────────────────────────────────────────────────┤
│Name: Justin                                                               │
|Course: CS2                                                                |
|Date: 10/30/2026                                                           |
│Log: Release 1.0                                                           |
|Bugs: None                                                                 │
│Bonus: score tracker and ai opponent 3                                     │                                                             
│Description: tic tac toe game, displays board, gets player moves, checks   |
|             winner, checks for draw, chooses first player, runs main game,|
|             and allows players to play again. Also has a score tracker    |
|             and an ai opponent.                                           |
|                                                                           |
|                                                                           |
└───────────────────────────────────────────────────────────────────────────┘
"""



import random                                                                      #import random module 

def display_board(board):                                                                              #display the board
    """
    Description: Prints the current 3x3 game board with row and column numbers.

    Parameters:
    - board (list): 3x3 2D list of the current game board.

    Returns: None
    """                                                                                      
    print("    1   2   3 ")                                                                            #display message
    print(f"1   {board[0][0]} | {board[0][1]} | {board[0][2]}")                                        #display first row of the board
    print("   ---|---|---")                                                                            #display message
    print(f"2   {board[1][0]} | {board[1][1]} | {board[1][2]}")                                        #display second row of the board
    print("   ---|---|---")                                                                            #display message
    print(f"3   {board[2][0]} | {board[2][1]} | {board[2][2]}")                                        #display third row of the board

def get_player_move(board, player):                                                                    #gets the players move
        """
        Description: Prompts player for a row and column until a valid or empty space is picked

        Parameters:
        - board (list): 3x3 2D list of the game board
        - player (str): Symbol (X or O) of player making the move

        Returns: row, col of the coordinates of the valid move
        """
        while True:                                                                                    #forever loop
            try:                                                                                       #get row and column from player
                row = int(input(f"Player {player}, enter the row (1-3): ") )  -1                       #get row from player    
                col = int(input(f"Player {player}, enter the column (1-3): ") )  -1                    #get column from player
                if row in range(3) and col in range(3) and board[row][col] == " ":                     #if the row and column is valid and space is empty                            
                    return row, col                                                                    #return the row and column
                else:                                                                                  #if the row and column is invalid or space is not empty               
                    print("Invalid move. Try again.")                                                  #display message
            except ValueError:                                                                         #if the input is not a number                        
                print("Invalid input. Enter a number.")                                                #display message                   

def check_winner(board):                                                                               #checks if there is a winner
        """
        Description: Checks all rows, columns, and diagonals on the board to see if player has won.

        Parameters:
        - board (list): 3x3 2D list of the game board

        Returns: (str) or none - X or O if there is a winner, or none if there is no winner
        """                                                              
        for row in range(3):                                                                           #iterate through each row                                     
            if board[row][0] == board[row][1] == board[row][2] != " ":                                 #if the row has the same symbol and is not empty                
                return board[row][0]                                                                   #return the winning symbol
        for col in range(3):                                                                           #iterate through each column            
            if board[0][col] == board[1][col] == board[2][col] != " ":                                 #if the column has the same symbol and is not empty              
                return board[0][col]                                                                   #return the winning symbol                             
        if board[0][0] == board[1][1] == board[2][2] != " ":                                           #if the diagonal has the same symbol and is not empty                                  
            return board[0][0]                                                                         #return the winning symbol                                      
        if board[0][2] == board[1][1] == board[2][0] != " ":                                           #if the diagonal has the same symbol and is not empty                                    
            return board[0][2]                                                                         #return the winning symbol
        return None                                                                                    #return none if there is no winner

def is_draw(board):                                                                                    #checks if the game is a draw  
        """
        Description: Checks if all 9 spaces on the game board are filled.

        Parameters:
        - board (list): 3x3 2D list of the game board

        Returns: True if all 9 spaces are filled, False if not
        """                                                                      
        count = 0                                                                                      #count the number of filled spaces on the board                                              
        for row in range(3):                                                                           #iterate through each row
            for col in range(3):                                                                       #iterate through each column
                if board[row][col] != " ":                                                             #if the space is not empty
                    count += 1                                                                         #increment the count
        return count == 9                                                                              #return if the count is equal to 9


def choose_first_player():                                                                             #chooses the first player
        """
        Description: Asks for player name, sets up player vs. player or player vs. computer
        and randomly selects who goes first.

        Parameters: None

        Returns: player X, player O, as first player to go
        and the names of player X, player O, and the starting player
        """
        player1_name = input("Enter name for Player 1: ")                                              #input name for player 1
        while True:                                                                                    #forever loop
            play_computer = input("Do you want to play against the computer? (yes/no): ").lower()      #input if the player wants to play against the computer
            if play_computer == "yes" or play_computer == "no":                                        #if the input is valid or not
                break                                                                                  #break the loop
            print("Invalid input. Enter 'yes' or 'no'.")                                               #display message
        if play_computer == "yes":                                                                     #if the player wants to play against the computer
            player2_name = "computer"                                                                  #set player 2 name to computer
        else:                                                                                          #if the player does not want to play against the computer
            player2_name = input("Enter name for Player 2: ")                                          #input name for player 2
        players = [player1_name, player2_name]                                                         #create a list of players
        player_X = players[0]                                                                          #set player X to player 1
        players.remove(player_X)                                                                       #remove player X from the list of players
        player_O = players[0]                                                                          #set player O to player 2
        first_player = random.choice([player_X, player_O])                                             #choose a random player to go first
        print(f"\n{player_X} is X and {player_O} is O.")                                               #display message
        print(f"{first_player} goes first.")                                                           #display message
        return player_X, player_O, first_player                                                        #return the players and the first player

def get_computer_move(board, computer_symbol):                                                         #gets the computers move
        """
        Description: Determines computers move by checking for a random open space.

        Parameters:
        - board (list): 3x3 2D list of the game board
        - compter_symbol (str): The symbol X or O assigned to the computer

        Returns: (row, col) of the coordinates of the computers move
        """
        print("Computer is making move")                                                               #display message
        opponent_symbol = "X" if computer_symbol == "O" else "O"                                       #set the player and the computer symbol
        for symbol in [computer_symbol, opponent_symbol]:                                              #iterate through the symbols
            for row in range(3):                                                                       #iterate through each row
                for col in range(3):                                                                   #iterate through each column
                    if board[row][col] == " ":                                                         #if the space is empty
                        board[row][col] = symbol                                                       #set the space to the symbol
                        if check_winner(board) == symbol:                                              #if the symbol is the winner                                      
                            board[row][col] = " "                                                      #set the space back to empty
                            return row, col                                                            #return the row and column of the winning move
                        board[row][col] = " "                                                          #set the space back to empty
        open_slots = [(row, col) for row in range(3) for col in range(3)                               #create a list of open slots on the board
                if board[row][col] == " "]                                                             #if the space is empty
        return random.choice(open_slots)                                                               #return a random open slot on the board


def play_game():                                                                                       #plays the game
        """
        Description: Runs game of Tic-Tac-Toe, and alternates turns until there is a winner or a draw.

        Parameters: None

        Returns: (str): X or O for the winning symbol, or Draw if the game ends in a tie
        """
        print("Welcome to Tic Tac Toe!")                                                               #display message
        board = [[" " for _ in range(3)] for _ in range(3)]                                            #create a 3x3 board                                
        player_X, player_O, current_player = choose_first_player()                                     #choose the first player
        if current_player == player_X:                                                                 #if the current player is player X
            current_symbol = "X"                                                                       #set the current symbol to X
        else:                                                                                          #if the current player is player O
            current_symbol = "O"                                                                       #set the current symbol to O
        while True:                                                                                    #forever loop
            display_board(board)                                                                       #display the board
            if current_player == "computer":                                                           #if the current player is the computer
                row, col = get_computer_move(board, current_symbol)                                    #get the computers move
            else:                                                                                      #if the current player is a human player                                        
                row, col = get_player_move(board, current_symbol)                                      #get the players move
            board[row][col] = current_symbol                                                           #set the space on the board to the current symbol

            winner = check_winner(board)                                                               #check if there is a winner
            if winner:                                                                                 #if there is a winner
                display_board(board)                                                                   #display the board
                print(f"{winner} You won the game")                                                    #display message
                return winner                                                                          #return the winner
            elif is_draw(board):                                                                       #if the game is a draw
                display_board(board)                                                                   #display the board
                print("The game is a draw")                                                            #display message
                return "Draw"                                                                          #return draw

            if current_symbol == "X":                                                                  #if the current symbol is X
                current_symbol = "O"                                                                   #set the current symbol to O
                current_player = player_O                                                              #set the current player to player O
            else:                                                                                      #if the current symbol is O
                current_symbol = "X"                                                                   #set the current symbol to X                                         
                current_player = player_X                                                              #set the current player to player X

if __name__ == "__main__":                                                                            

    X_wins = 0                                                                                         #Initialize the number of wins for player X                                           
    O_wins = 0                                                                                         #Initialize the number of wins for player O
    draws = 0                                                                                          #Initialize the number of draws
    while True:                                                                                        #forever loop
        winner = play_game()                                                                           #play the game and get the winner  
        if winner == "X":                                                                              #if player X wins increment the X_wins counter
            X_wins += 1                                                                                #wins for player X
        elif winner == "O":                                                                            #if player O wins increment the O_wins counter
            O_wins += 1                                                                                #wins for player O
        else:                                                                                          #if the game is a draw increment the draws counter
            draws += 1                                                                                 #draws counter
        print(f"Scores -  X:{X_wins},  O:{O_wins},  Draws:{draws}")                                    #display the scores

        while True:                                                                                    #forever loop 
            play_again = input("Do you want to play again? (yes/no): ").lower()                        #ask the player if they want to play again
            if play_again == "yes" or play_again == "no":                                              #if the input is valid or not
                break                                                                                  #break the loop
            print("Invalid input. Enter 'yes' or 'no'.")                                               #display message
            if play_again == "no":                                                                     #if the player does not want to play again
                print("Thanks for playing")                                                            #display message
                break                                                                                  #break the loop