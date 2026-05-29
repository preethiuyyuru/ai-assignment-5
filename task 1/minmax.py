import math
def print_board(board):
    for i in range(0, 9, 3):
        print(board[i] + " | " + board[i+1] + " | " + board[i+2])
        if i < 6:
            print("---------")

def check_winner(board):
    win_patterns = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for pattern in win_patterns:
        a, b, c = pattern
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    return None

def is_draw(board):
    return " " not in board

def minimax(board, depth, is_maximizing):

    winner = check_winner(board)

    if winner == "X":
        return 1

    if winner == "O":
        return -1

    if is_draw(board):
        return 0

    if is_maximizing:

        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"

                score = minimax(board, depth + 1, False)

                board[i] = " "

                best_score = max(score, best_score)

        return best_score

    else:

        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"

                score = minimax(board, depth + 1, True)

                board[i] = " "

                best_score = min(score, best_score)

        return best_score

def ai_move(board):

    best_score = -math.inf
    move = -1

    for i in range(9):

        if board[i] == " ":

            board[i] = "X"

            score = minimax(board, 0, False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "X"

board = [" "] * 9

print("Positions:")
print("0 | 1 | 2")
print("---------")
print("3 | 4 | 5")
print("---------")
print("6 | 7 | 8")

while True:

    print("\nCurrent Board:")
    print_board(board)

    position = int(input("Enter position (0-8): "))

    if board[position] != " ":
        print("Invalid move")
        continue

    board[position] = "O"

    if check_winner(board) == "O":
        print_board(board)
        print("You Win!")
        break

    if is_draw(board):
        print_board(board)
        print("Draw!")
        break

    ai_move(board)

    if check_winner(board) == "X":
        print_board(board)
        print("AI Wins!")
        break

    if is_draw(board):
        print_board(board)
        print("Draw!")
        break