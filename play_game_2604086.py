"""
Import code from naughtandcrosses.py.
Runs the main game.
"""

from noughtsandcrosses_2604086 import welcome, menu, play_game, save_score, load_scores, display_leaderboard

def main():
    """
    Run the game untill user press q. 
    Setup the board, save/display scores.
    """

    # Show the position of the board
    board = [ ['1','2','3'],\
              ['4','5','6'],\
              ['7','8','9']]

    welcome(board)
    total_score = 0

    # Keep running the program until user press q.
    while True:
        choice = menu()
        if choice == '1':
            score = play_game(board)
            total_score += score
            print('Your current score is:',total_score)
        if choice == '2':
            save_score(total_score)
        if choice == '3':
            leader_board = load_scores()
            display_leaderboard(leader_board)
        if choice == 'q':
            print('Thank you for playing the "Unbeatable Noughts and Crosses" game.')
            print('Good bye')
            return



# Program execution begins here
if __name__ == '__main__':
    main()
