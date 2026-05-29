import math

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

# Heuristic Evaluation Function
def evaluate(board):

    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    score = 0

    for win in wins:

        line = [board[i] for i in win]

        if line.count("X") == 2 and line.count(" ") == 1:
            score += 10

        if line.count("O") == 2 and line.count(" ") == 1:
            score -= 10

    return score

def alphabeta(board, depth, alpha, beta, maximizing):

    winner = check_winner(board)

    if winner == "X":
        return 100

    if winner == "O":
        return -100

    if is_draw(board):
        return 0

    # Depth limit for heuristic search
    if depth == 3:
        return evaluate(board)

    if maximizing:

        best = -math.inf

        for i in range(9):

            if board[i] == " ":

                board[i] = "X"

                score = alphabeta(
                    board,
                    depth + 1,
                    alpha,
                    beta,
                    False
                )

                board[i] = " "

                best = max(best, score)
                alpha = max(alpha, best)

                if beta <= alpha:
                    break

        return best

    else:

        best = math.inf

        for i in range(9):

            if board[i] == " ":

                board[i] = "O"

                score = alphabeta(
                    board,
                    depth + 1,
                    alpha,
                    beta,
                    True
                )

                board[i] = " "

                best = min(best, score)
                beta = min(beta, best)

                if beta <= alpha:
                    break

        return best

def ai_move(board):

    best_score = -math.inf
    move = -1

    for i in range(9):

        if board[i] == " ":

            board[i] = "X"

            score = alphabeta(
                board,
                0,
                -math.inf,
                math.inf,
                False
            )

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "X"

board = [" "] * 9

print("HEURISTIC ALPHA-BETA SEARCH")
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

    ai_move(board)

    if check_winner(board) == "X":
        print_board(board)
        print("AI Wins!")
        break

    if is_draw(board):
        print_board(board)
        print("Draw!")
        break