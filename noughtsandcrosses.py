import random
import os.path
import json
random.seed()

def draw_board(board):
    #to draw the board
    print('-' * 13)
    for row in board:
        print("| " + " | ".join(row) + " |")
        print('-' * 13)

def welcome(board):
    # prints the welcome message
    print('Welcome to the "Unbeatable Noughts and Crosses" game.')
    print("The board layout is shown below:")

    # display the board by calling draw_board(board)
    draw_board(board)
    print("When prompted, enter the number corresponding to the square you want.")
   

def initialise_board(board):
    #setting all elements of the board to one space ' '
    for i in range(3):
        for j in range(3):
            board[i][j] = ' '
 
    return board
    
def get_player_move(board):
    #to ask the user for the cell to put the X in,
    while True:
        try:
            user_move = int(input("\n\t\t   1 2 3\n\t\t   4 5 6\nChoose your square:7 8 9: "))
            if 1 <= user_move <= 9:
                row = (user_move - 1) // 3
                col = (user_move - 1) % 3

                if board[row][col] == ' ':
                    return row, col
                else:
                    print("Already occupied.")
            else:
                print("Enter a number from 1 to 9.")
        except ValueError:
            print("Enter a digit from 1 to 9.")

    
def choose_computer_move(board):
    # code to let the computer chose a cell to put a nought in
    while True:
        computer_move = random.randint(1, 9)
        row = (computer_move - 1) // 3
        col = (computer_move - 1) % 3

        if board[row][col] == ' ':
    # return row and col
            return row, col


def check_for_win(board, mark):
    #code to check if either the player or the computer has won
    for i in range(3):
        if (board[i][0] == board[i][1] == board[i][2] == mark) or \
           (board[0][i] == board[1][i] == board[2][i] == mark):
            return True

    if (board[0][0] == board[1][1] == board[2][2] == mark) or \
       (board[0][2] == board[1][1] == board[2][0] == mark):
        return True
    #return True if someone won, False otherwise
    return False

def check_for_draw(board):
    #code to check if all cells are occupied
    for row in range(3):
        for col in range(3):
            if board[row][col] == ' ':
                return False
    #return True if it is, False otherwise
    return True
        
def play_game(board):
    initialise_board(board)
    draw_board(board)
    while True:
        row, col=get_player_move(board)
        board[row][col] = 'X'
        if check_for_win(board, "X"):
            draw_board(board)
            print("you win!!")
            return 1
        if check_for_draw(board):
            draw_board(board)
            print("Draw!!!")
            return 0
        row, col=choose_computer_move(board)
        board[row][col] = 'O'
        draw_board(board)
        if check_for_win(board, "O"):
            print("Computer wins!!!")
            return -1
        if check_for_draw(board):
            print("Draw!!!")
            return 0
                    
                
def menu():
    print("Enter one of the following options:")
    print("    1 - Play the game")
    print("    2 - Save your score in the leaderboard")
    print("    3 - Load and display the leaderboard")
    print("    q - End the program")
    while True:
        choice = input("1, 2, 3, or q: ")
        if choice in ["1", "2", "3", "q"]:
            return choice
        else:
            print("Invalid choice.")

    

def load_scores():
    leaders = {}
    if os.path.isfile('leaderboard.txt'):
        try:
            with open('leaderboard.txt', 'r', encoding='utf-8') as file:
                leaders = json.load(file)
        except json.JSONDecodeError as e:
            print(f"Error!! Unable to decode JSON from the file {e}.")
    return leaders
    
def save_score(score):
    name = input("Enter your name: ")
    leaderboard_data = load_scores()
    leaderboard_data[name] = score
    try:
        with open('leaderboard.txt', 'w', encoding='utf-8') as file:
            json.dump(leaderboard_data, file)
    except TypeError as e:
        print(f"Error occurred while saving score: {e}")
   


def display_leaderboard(leaders):
    if not leaders:
        print("no record found ")
    else:
        sorted_leaders = sorted(leaders.items(), key=lambda x: x[1], reverse=True)
        print("Leaderboard Scores:")
        for name, score in sorted_leaders:
            print(f"{name}: {score}")
 

