import math

# Board
board = [" " for _ in range(9)]

def print_board():
    for i in range(3):
        print(board[i*3:(i+1)*3])

def check_winner(b, player):
    win_states = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    return any(all(b[i] == player for i in combo) for combo in win_states)

def is_full(b):
    return " " not in b

# Minimax
def minimax(b, depth, is_max):
    if check_winner(b, "O"):
        return 1
    if check_winner(b, "X"):
        return -1
    if is_full(b):
        return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                best = max(best, minimax(b, depth+1, False))
                b[i] = " "
        return best
    else:
        best = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                best = min(best, minimax(b, depth+1, True))
                b[i] = " "
        return best

def best_move():
    best_val = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            val = minimax(board, 0, False)
            board[i] = " "
            if val > best_val:
                best_val = val
                move = i
    return move

# Game loop
while True:
    print_board()
    pos = int(input("Enter position (0-8): "))
    board[pos] = "X"

    if check_winner(board, "X"):
        print("You win!")
        break

    if is_full(board):
        print("Draw!")
        break

    ai_move = best_move()
    board[ai_move] = "O"

    if check_winner(board, "O"):
        print_board()
        print("AI wins!")
        break

    if is_full(board):
        print("Draw!")
        break