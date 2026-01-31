import random
import os.path
import json
random.seed()

def draw_board(board):
    # develop code to draw the board
    turn = "X"
    print("\n")
    print(board[0][0] + " | " + board[0][1] + " | " + board[0][2])
    print("-" * 9)
    print(board[1][0] + " | " + board[1][1] + " | " + board[1][2])
    print("-" * 9)
    print(board[2][0] + " | " + board[2][1] + " | " + board[2][2])

def welcome(board):
    # prints the welcome message
    print("Welcome to Tic Tac Toe! \n")

    # display the board by calling draw_board(board)
    draw_board(board)

def initialise_board(board):
    # develop code to set all elements of the board to one space ' '
    board = [
                [' ',' ',' '],
                [' ',' ',' '],
                [' ',' ',' ']
            ]
    return board
    
def get_player_move(board):
    # develop code to ask the user for the cell to put the X in,
    # and return row and col
    while True:
        try:
            user_choice = int(input("Enter your choice (1-9): "))
            if user_choice < 1 or user_choice > 9:
                print("Please enter a number between 1 and 9")
                continue
                
            choice_idx = user_choice - 1
            row = choice_idx // 3
            col = choice_idx % 3
            
            if board[row][col] != " ":
                print("That cell is already occupied. Try again.")
                continue
                
            return row, col
        except ValueError:
            print("Please enter a valid number")

def choose_computer_move(board):
#     # develop code to let the computer chose a cell to put a nought in
#     # and return row and col
        comp_choice = random.randint(0,8)
        while True:
            comp_choice = random.randint(0, 8)
            row = comp_choice // 3
            col = comp_choice % 3

            if board[row][col] == " ":
                return row, col


def check_for_win(board, mark):
#     # develop code to check if either the player or the computer has won
#     # return True if someone won, False otherwise
    win_patterns = [
            [0,1,2],
            [3,4,5],
            [6,7,8],
            [0,3,6],
            [1,4,7],
            [2,5,8],
            [0,4,8],
            [2,4,6]
        ]
    pos = [
        board[0][0], board[0][1], board[0][2],
        board[1][0], board[1][1], board[1][2],
        board[2][0], board[2][1], board[2][2]
    ]

    for pattern in win_patterns:
        if pos[pattern[0]] == pos[pattern[1]] == pos[pattern[2]] == mark:
            return True

    return False

def check_for_draw(board):
#     # develop cope to check if all cells are occupied
#     # return True if it is, False otherwise
    for row in board:
            if " " in row:
                return False
    return True
        
def play_game(board):
    # develop code to play the game
    # star with a call to the initialise_board(board) function to set
    # the board cells to all single spaces ' '
    # then draw the board
    # then in a loop, get the player move, update and draw the board
    # check if the player has won by calling check_for_win(board, mark),
    # if so, return 1 for the score
    # if not check for a draw by calling check_for_draw(board)
    # if drawn, return 0 for the score
    # if not, then call choose_computer_move(board)
    # to choose a move for the computer
    # update and draw the board
    # check if the computer has won by calling check_for_win(board, mark),
    # if so, return -1 for the score
    # if not check for a draw by calling check_for_draw(board)
    # if drawn, return 0 for the score
    #repeat the loop
    board = initialise_board(board)
    draw_board(board)


    while True:
        # Player move
        row, col = get_player_move(board)
        board[row][col] = "X"
        draw_board(board)

        if check_for_win(board, "X"):
            print("You win!")
            return 1

        if check_for_draw(board):
            print("It's a draw!")
            return 0

        # Computer move
        row, col = choose_computer_move(board)
        board[row][col] = "O"
        print("Computer move:")
        draw_board(board)

        if check_for_win(board, "O"):
            print("Computer wins!")
            return -1

        if check_for_draw(board):
            print("It's a draw!")
            return 0
                    
                
def menu():
    # get user input of either '1', '2', '3' or 'q'
    # 1 - Play the game
    # 2 - Save score in file 'leaderboard.txt'
    # 3 - Load and display the scores from the 'leaderboard.txt'
    # q - End the program

    while True:
        print("\nMenu")
        print("1 - Play the game")
        print("2 - Save score")
        print("3 - Display leaderboard")
        print("q - Quit")

        choice = input("Enter your choice: ")

        if choice in ['1', '2', '3', 'q']:
            return choice
        else:
            print("Invalid choice. Try again.")

def load_scores():
    # develop code to load the leaderboard scores
    # from the file 'leaderboard.txt'
    # return the scores in a Python dictionary
    # with the player names as key and the scores as values
    # return the dictionary in leaders
    leaders = {}

    if not os.path.exists("leaderboard.txt"):
        return leaders

    with open("leaderboard.txt", "r") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) == 2:
                name, score = parts
                leaders[name] = int(score)

    return leaders
    
def save_score(score):
    # develop code to ask the player for their name
    # and then save the current score to the file 'leaderboard.txt'
    name = input("Enter your name: ")

    with open("leaderboard.txt", "a") as file:
        file.write(name + " " + str(score) + "\n")

    print("Score saved!")
    return

def display_leaderboard(leaders):
#     # develop code to display the leaderboard scores
#     # passed in the Python dictionary parameter leader
    print("\nLeaderboard:")
    
    if not leaders:
        print("No scores available.")
        return

    for name, score in leaders.items():
        print(name, ":", score)    

