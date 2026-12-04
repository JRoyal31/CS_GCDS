""""
┌───────────────────────────────────────────────────────────────────────────┐
│                            Flower Box                                     │
├───────────────────────────────────────────────────────────────────────────┤
│Name: Justin Royal                                                         │
|Course: CS2                                                                |
|Date: 11/30/2026                                                           |
│Log: Release 1.0                                                           |
|Bugs: None                                                                 │
│Bonus: None                                                                │                                                             
│Description: A Battleship game played against the                          │
│computer on 5x5 grids. Game is played against a computer, both of you get  |
|4 dots that are randomly placed. The player has 20 instead of 10 turns to  |
|enter coordinates and sink all 4 hidden enemy dots before running out of   |
|turns or losing to the computer. Made the game to 20 turns, so if you use  |
|up all your turns and dont sink all the ships before you lose. And if the  |
|computer sinks your randomly placed ships befroe you sink theirs you lose. |
|                                                                           |
|                                                                           |
└───────────────────────────────────────────────────────────────────────────┘
"""



import random                                                                                                               #random module


def init_board():
    """
    Description: Initializes and returns a 5x5 game board filled with empty water cells.

    Parameters: None

    Returns: list 2D list 5x5 of the empty game board
    """                                                                                                                     #initializes the board with empty cells
    board = [
        ['🟦', '🟦', '🟦', '🟦', '🟦'],
        ['🟦', '🟦', '🟦', '🟦', '🟦'],
        ['🟦', '🟦', '🟦', '🟦', '🟦'],
        ['🟦', '🟦', '🟦', '🟦', '🟦'],
        ['🟦', '🟦', '🟦', '🟦', '🟦']
    ]
    return board                                                                                                            #returns empty cells


def printBoard(board, reveal_dots):                                                                                         #prints the board with or without revealed dots                                       
    """
    Description: Prints the 5x5 game board with row and column numbers. If reveal_dots is False, 
    hides all ships by displaying them as empty cells.

    Parameters:
    board: 2D list of the current game board
    reveal_dots: indicate whether ships should be visible or hidden

    Returns: None
    """                                                                                                                      #prints board with or without revealed dots
    display = f"""     1   2    3    4    5                                                                                  
   --- |--- |--- |--- |---
1   {board[0][0]} | {board[0][1]} | {board[0][2]} | {board[0][3]} | {board[0][4]}
   --- |--- |--- |--- |---
2   {board[1][0]} | {board[1][1]} | {board[1][2]} | {board[1][3]} | {board[1][4]}
   --- |--- |--- |--- |---
3   {board[2][0]} | {board[2][1]} | {board[2][2]} | {board[2][3]} | {board[2][4]}
   --- |--- |--- |--- |---
4   {board[3][0]} | {board[3][1]} | {board[3][2]} | {board[3][3]} | {board[3][4]}
   --- |--- |--- |--- |---
5   {board[4][0]} | {board[4][1]} | {board[4][2]} | {board[4][3]} | {board[4][4]}"""

    if reveal_dots == False:                                                                                                #if the dots are not revealed
        display = display.replace('🚢', '🟦')                                                                              #replace the dots with empty cells (needed help with this used with reveal dots to replace a dot with an empty cell on the board)

    print(display)                                                                                                          #display board


def printStatus(turnsLeft, dotsLeft):                                                                                       #prints the players current game status and shows turns left and ships remaining
    """
    Description: Prints the players current game status, shows turns left and ships remaining.

    Parameters:
    turnsLeft: int representing the number of turns remaining
    dotsLeft: int representing the number of ships still on the board

    Returns:
    None
    """                                                                                                                     #prints the number of turns left and number of dots remaining
    print(f"Turns Left: {turnsLeft}, Ships Remaining: {dotsLeft}")                                                          #display the number of turns left and number of dots remaining


def placedots(board, numdots):                                                                                              #places the certain number of dots on the board at random locations
    """
    Description: Randomly places a specific number of ships/dotson the board.
    While loop used to make sure ships are not placed on top of other ships.

    Parameters:
    board: 2D list representing the game board to change
    numdots: int representing the number of ships to place

    Returns:
    None
    """                                                                                           
    for i in range(numdots):                                                                                                #loop for the number of dots to place
        row = random.randint(0, 4)                                                                                          #generate random row between 0 and 4
        col = random.randint(0, 4)                                                                                          #generate random column between 0 and 4
        while board[row][col] == '🚢':                                                                                     #if the cell already has a dot in it (bug fixed, used while instead of if to make sure the dot is not placed on top of another dot)
            row = random.randint(0, 4)                                                                                      #generate a new random row
            col = random.randint(0, 4)                                                                                      #generate a new random column                                                  
        board[row][col] = '🚢'                                                                                             #place dot at the random location

def isValidCell(row, col, size):                                                                                            #check if the cell is valid based on the size of the board
    """
    Description: Checks if the given row and column coordinates fall within the 5x5 board boundaries.

    Parameters:
    row: int representing the row index to check
    col: int representing the column index to check
    size: int representing the size of the board

    Returns:
    True if both row and col are valid, or False if otherwise
    """
    valid_spots = [0, 1, 2, 3, 4]                                                                                           #list of valid spots on the board
    if row in valid_spots and col in valid_spots:                                                                           #if the row and column are in the valid spots
        return True                                                                                                         #return true
    else:                                                                                                                   #if the row and column are not in the valid spots
        return False                                                                                                        #return false                                               


def countdotsLeft(board):                                                                                                   #counts the number of dots left on the board
    """
    Description: Counts and returns the total number of ships not hit that are remaining on the board.

    Parameters:
    board: 2D list representing the current game board

    Returns:
    int: the number of ships remaining on the board
    """
    count = 0                                                                                                               #initialize count to 0
    for row in range(5):                                                                                                    #loop for each row on the board
        for col in range(5):                                                                                                #loop for each column on the board
            if board[row][col] == '🚢':                                                                                    #if the cell has a ship in it
                count += 1                                                                                                 #increment count by 1
    return count                                                                                                           #return the dots that are left


def get_shot(row, col):                                                                                                     #return valid or invalid based on the row and column inputed by the player
    """
    Description: Validates the players shot coordinates using isValidCell.

    Parameters:
    row: int representing the targeted row index
    col: int representing the targeted column index

    Returns:
    str: "Valid" if the coordinates are on the board, or "Invalid" if its not bounds
    """
    if not isValidCell(row, col, 5):                                                                                        #if the cell is not valid
        return "Invalid"                                                                                                    #return invalid
    else:                                                                                                                   #if the cell is valid
        return "Valid"                                                                                                      #return valid


def fire_shot(board, row, col):                                                                                             #fires a shot at specified row and column
    """
    Description: Processes the shot at the specified row and column,
    and updates the board to '💥' for a hit or '❌' for a miss.

    Parameters:
    board: 2D list representing the current game board
    row: int representing the targeted row index
    col: int representing the targeted column index

    Returns:
    str: "Hit💥" if a ship was hit, "Miss💧" if empty water was hit, or "Already Fired" if the cell was already targeted
    """
    if board[row][col] == '🚢':                                                                                             #if the cell has a ship in it
        board[row][col] = '💥'                                                                                              #change cell to a hit
        return "Hit💥"                                                                                                      #return hit
    elif board[row][col] == '🟦':                                                                                           #if the cell is empty
        board[row][col] = '❌'                                                                                              #change cell to a miss
        return "Miss💧"                                                                                                     #return miss
    else:                                                                                                                   #if the cell has been fired at already
        return "Already Fired"                                                                                              #return already fired


def report_result(result):                                                                                                  #reports the result of the shot fired
    """
    Description: Prints message describing the outcome of a shot.

    Parameters:
    result: a string representing the shot outcome "Hit💥", "Miss💧", "Already Fired", or "Invalid".

    Returns:
    None
    """
    if result == "Hit💥":                                                                                                   #if the result is a hit
        print("You hit a ship💥")                                                                                           #display message
    elif result == "Miss💧":                                                                                                #if the result is a miss                                              
        print("You missed💧")                                                                                               #display message
    elif result == "Already Fired":                                                                                         #if the result is already fired
        print("You already fired at this location")                                                                         #display message
    elif result == "Invalid":                                                                                               #if the result is invalid                                        
        print("Invalid coordinates. Enter a row and column between 1 and 5.")                                               #display message


def is_game_over(turnsLeft, dotsLeft):                                                                                      #checks if the game is over
    """
    Description: Determines whether the game ended by checking if the player is out of turns or all ships have sunk.

    Parameters:
    turnsLeft: int representing the number of turns remaining
    dotsLeft: int representing the number of ships remaining

    Returns:
    True if turnsLeft is 0 or dotsLeft is 0, or False if otherwise
    """
    if turnsLeft == 0 or dotsLeft == 0:                                                                                     #if there are no turns or dots left
        return True                                                                                                         #return true
    else:                                                                                                                   #if there are turns and dots left
        return False                                                                                                        #return false


def play_game():                                                                                                            #main function to play game
    player_board = init_board()                                                                                             #initialize the players board
    computer_board = init_board()                                                                                           #initialize the computers board
    numShips = 4                                                                                                            #set number of ships to 4
    player_turns = 20                                                                                                       #set number of turns to 20

    placedots(player_board, numShips)                                                                                       #place dots on players board
    placedots(computer_board, numShips)                                                                                     #place dots on computers board
    player_dots = countdotsLeft(player_board)                                                                               #count dots on players board
    computer_dots = countdotsLeft(computer_board)                                                                           #count dots on computers board

    for turn in range(100):                                                                                                 #loop for a maximum of 100 turns (bug if you make 100 errors it breaks and goes to game over before the game is actually over)
        if is_game_over(player_turns, computer_dots) or player_dots == 0:                                                   #if the game is over or the player has no dots left
            break                                                                                                           #break the loop

        print("Player Board")                                                                                               #display message
        printBoard(player_board, True)                                                                                      #print players board with dots revealed

        print(" Computer Board")                                                                                            #display message                                             
        printBoard(computer_board, False)                                                                                   #print computers board with dots hidden

        printStatus(player_turns, computer_dots)                                                                            #print number of turns left and number of dots remaining                                             

        try:                                                                                                                #get user input for row and column
            row = int(input("Enter row (1-5): ")) - 1                                                                       #get input for row 
            col = int(input("Enter column (1-5): ")) - 1                                                                    #get input for column 
        except ValueError:                                                                                                  #if the input is not a number
            print("Invalid Input")                                                                                          #display message
            continue                                                                                                        #continue to the next part of the loop

        result = get_shot(row, col)                                                                                         #get the result of the shot fired
        if result == "Valid":                                                                                               #if the shot is valid                                    
            result = fire_shot(computer_board, row, col)                                                                    #fire the shot at the computers board
            report_result(result)                                                                                           #report the result of the shot fired
            if result == "Already Fired":                                                                                   #if the result is already fired
                continue                                                                                                    #continue to the next part of the loop  
            if result == "Hit💥":                                                                                           #if the result is a hit                                  
                computer_dots -= 1                                                                                          #decrease by 1 dot remaining on hit     
            player_turns -= 1                                                                                               #decrease by 1 turn remaining on hit or miss
        else:                                                                                                               #if the shot is invalid
            report_result(result)                                                                                           #report the invalid shot
            continue                                                                                                        #continue to the next part of the loop                                              

        if computer_dots == 0:                                                                                              #if there are no computer dots left
            break                                                                                                           #break loop                                                

        print("Computers Turn")                                                                                             #display message
        computer_row = random.randint(0, 4)                                                                                 #generate a random row for the computer
        computer_col = random.randint(0, 4)                                                                                 #generate a random column for the computer
        while player_board[computer_row][computer_col] == '💥' or player_board[computer_row][computer_col] == '❌':        #if the computer has already fired at a place (bug fixed, used while instead of if to make sure the computer does not fire at the same location again)
            computer_row = random.randint(0, 4)                                                                             #generate a new random row
            computer_col = random.randint(0, 4)                                                                             #generate a new random column

        computer_result = fire_shot(player_board, computer_row, computer_col)                                               #fire shot at the players board
        print(f"Computer fired at row {computer_row + 1}, column {computer_col + 1}")                                       #display message with the row and column the computer fired at

        if computer_result == "Hit💥":                                                                                      #if the computer hit a ship
            print("Computer hit a ship💥")                                                                                  #display message
            player_dots -= 1                                                                                                 #decrease by 1 dots remaining on hit
        else:                                                                                                                #if the computer missed
            print("Computer missed💧")                                                                                      #display message                                   

    print(" Final Board")                                                                                                    #display message                                          
    printBoard(computer_board, True)                                                                                         #print board with all dots revealed at game over
    if computer_dots == 0:                                                                                                   #if there are no computer dots left
        print("Game Over. You win, You found all the dots!")                                                                 #display message for winning
    elif player_turns == 0:                                                                                                  #if player ran out of turns
        print("Game Over. You ran out of turns")                                                                             #display message for losing
    else:
        print("Game Over. Computer found all your dots")                                                                     #display message if computer won

input("Dot Wars. Press Enter to start the game")                                                                             #display welcome message and ask for input
play_game()                                                                                                                  #play the game