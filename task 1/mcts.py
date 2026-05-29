import random

def print_board(board):
    for i in range(0, 9, 3):
        print(board[i] + " | " + board[i+1] + " | " + board[i+2])
        if i < 6:
            print("---------")

def check_winner(board):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for win in wins:
        a, b, c = win
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None

def is_draw(board):
    return " " not in board

def available_moves(board):
    return [i for i in range(9) if board[i] == " "]

def simulate_game(board, player):

    temp_board = board[:]
    current_player = player

    while True:

        winner = check_winner(temp_board)

        if winner:
            return winner

        if is_draw(temp_board):
            return "Draw"

        move = random.choice(available_moves(temp_board))
        temp_board[move] = current_player

        current_player = "O" if current_player == "X" else "X"

def mcts_move(board):

    best_move = None
    best_score = -1

    for move in available_moves(board):

        wins = 0

        for _ in range(100):

            temp_board = board[:]
            temp_board[move] = "X"

            result = simulate_game(temp_board, "O")

            if result == "X":
                wins += 1

        if wins > best_score:
            best_score = wins
            best_move = move

    board[best_move] = "X"

board = [" "] * 9

print("MONTE CARLO TREE SEARCH")
print("Positions:")
print("0 | 1 | 2")
print("---------")
print("3 | 4 | 5")
print("---------")
print("6 | 7 | 8")

while True:

    print("\nCurrent Board:")
    print_board(board)

    pos = int(input("Enter position (0-8): "))

    if board[pos] != " ":
        print("Invalid move")
        continue

    board[pos] = "O"

    if check_winner(board) == "O":
        print_board(board)
        print("You Win!")
        break

    if is_draw(board):
        print_board(board)
        print("Draw!")
        break

    mcts_move(board)

    if check_winner(board) == "X":
        print_board(board)
        print("AI Wins!")
        break

    if is_draw(board):
        print_board(board)
        print("Draw!")
        break