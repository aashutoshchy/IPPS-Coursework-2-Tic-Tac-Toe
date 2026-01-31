"""
Tic Tac Toe game.
Player or Computer wins the marks horizontally(row), vertically(column) or Diagonally.
"""

import random
import os.path
import json
random.seed()

def draw_board(board):
    """
    Draw the board on screen
    """
    print("\n")
    print(board[0][0] + " | " + board[0][1] + " | " + board[0][2])
    print("-" * 9)
    print(board[1][0] + " | " + board[1][1] + " | " + board[1][2])
    print("-" * 9)
    print(board[2][0] + " | " + board[2][1] + " | " + board[2][2])

def welcome(board):
    """
    prints the welcome message
    """
    print("Welcome to Tic Tac Toe! \n")

    # display the board by calling draw_board(board)
    draw_board(board)

def initialise_board(board):
    """
    sets all elements of the board empty.
    """
    board = [
                [' ',' ',' '],
                [' ',' ',' '],
                [' ',' ',' ']
            ]
    return board

def get_player_move(board):
    """
    Ask the user for the position of 'X'
    """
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
                print("That cell has already been occupied. Please try again.")
                continue

            return row, col
        except ValueError:
            print("Please enter a valid number")

def choose_computer_move(board):
    """
    Generate random number from 0 to 8 for 'O' Computer Position.
    """
    while True:
        comp_choice = random.randint(0, 8)
        row = comp_choice // 3
        col = comp_choice % 3

        if board[row][col] == " ":
            return row, col


def check_for_win(board, mark):
    """
    Check each pattern and the element of the index.
    If all elements of the index are same then return true.
    """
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
    """
    Check if all cells are filled, if yes and no one is winner then its draw.
    """
    for row in board:
        if " " in row:
            return False
    return True

def play_game(board):
    """
    Starts the game. Ask the player for X's move and generate Computer move.
    Check for win or draw.
    """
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
    """
    Prints menu and ask the player for multiple options.
    Keep asking user until valid choice.
    """
    while True:
        print("\nMenu")
        print("1 - Play the game")
        print("2 - Save score")
        print("3 - Display leaderboard")
        print("q - Quit")

        choice = input("Enter your choice: ")

        if choice in ['1', '2', '3', 'q']:
            return choice
        print("Invalid choice. Try again.")

def load_scores():
    """
    Return dict with player name and scores or empty if file is missing..
    Overwrite the same names.
    """
    leaders = {}
    try:
        if not os.path.exists("leaderboard.txt"):
            return leaders

        with open("leaderboard.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 2:
                    name, score = parts
                    leaders[name] = int(score)
    except FileNotFoundError:
        pass
    return leaders

def save_score(score):
    """
    Ask the player for their name.
    Save the current score to leaderboard.txt file.
    """
    name = input("Enter your name: ")

    try:
        with open("leaderboard.txt", "r", encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    data[name] = score

    with open("leaderboard.txt", "w", encoding="utf-8") as file:
        json.dump(data, file)

    print("Score saved!")
    return

def display_leaderboard(leaders):
    """
    Display the leaders with their name and score.
    """
    print("\nLeaderboard:")

    if not leaders:
        print("No scores available.")
        return

    for name, score in leaders.items():
        print(name, ":", score)
