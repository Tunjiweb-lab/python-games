# AI Tic-Tac-Toe - Python 3.14.2
import math

# Initialize board
board = [" " for _ in range(9)]

def print_board():
    print()
    for i in range(3):
        row = "|".join(board[i*3:(i+1)*3])
        print(f" {row} ")
        if i < 2:
            print("---+---+---")
    print()

def check_winner(b, player):
    win_combinations = [
        [0,1,2],[3,4,5],[6,7,8],  # rows
        [0,3,6],[1,4,7],[2,5,8],  # columns
        [0,4,8],[2,4,6]           # diagonals
    ]
    for combo in win_combinations:
        if all(b[i] == player for i in combo):
            return True
    return False

def is_draw(b):
    return all(cell != " " for cell in b)

def minimax(b, depth, is_maximizing):
    if check_winner(b, "O"):
        return 1
    if check_winner(b, "X"):
        return -1
    if is_draw(b):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, depth+1, False)
                b[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, depth+1, True)
                b[i] = " "
                best_score = min(score, best_score)
        return best_score

def ai_move():
    best_score = -math.inf
    move = 0
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

# Game loop
print("You are X, AI is O")
while True:
    print_board()

    # Player move
    try:
        move = int(input("Enter your move (0-8): "))
        if board[move] != " ":
            print("Spot already taken!")
            continue
        board[move] = "X"
    except (ValueError, IndexError):
        print("Invalid move! Choose 0-8.")
        continue

    # Check if player won
    if check_winner(board, "X"):
        print_board()
        print("🎉 You win!")
        break

    if is_draw(board):
        print_board()
        print("😐 It's a draw!")
        break

    # AI move
    ai_move()

    # Check if AI won
    if check_winner(board, "O"):
        print_board()
        print("🤖 AI wins!")
        break

    if is_draw(board):
        print_board()
        print("😐 It's a draw!")
        break
