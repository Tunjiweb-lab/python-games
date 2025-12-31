import pygame
import sys
import math

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 400, 500  # Extra space for scoreboard and restart button
LINE_WIDTH = 5
CELL_SIZE = WIDTH // 3
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Tic-Tac-Toe")

# Colors
WHITE = (245, 245, 245)
BLACK = (0, 0, 0)
BLUE = (50, 50, 255)
RED = (255, 50, 50)
GREEN = (50, 200, 50)
GRAY = (200, 200, 200)

# Fonts
font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 30)

# Board
board = [" " for _ in range(9)]
player_score = 0
ai_score = 0

def draw_board():
    screen.fill(WHITE)
    # Draw cells
    for i in range(1, 3):
        pygame.draw.line(screen, BLACK, (CELL_SIZE*i, 0), (CELL_SIZE*i, CELL_SIZE*3), LINE_WIDTH)
        pygame.draw.line(screen, BLACK, (0, CELL_SIZE*i), (CELL_SIZE*3, CELL_SIZE*i), LINE_WIDTH)

    # Draw X and O
    for i, cell in enumerate(board):
        row = i // 3
        col = i % 3
        x_center = col * CELL_SIZE + CELL_SIZE // 2
        y_center = row * CELL_SIZE + CELL_SIZE // 2
        if cell == "X":
            pygame.draw.line(screen, BLUE, 
                             (x_center - 30, y_center - 30), 
                             (x_center + 30, y_center + 30), 5)
            pygame.draw.line(screen, BLUE, 
                             (x_center + 30, y_center - 30), 
                             (x_center - 30, y_center + 30), 5)
        elif cell == "O":
            pygame.draw.circle(screen, RED, (x_center, y_center), 30, 5)

    # Draw scoreboard
    player_text = small_font.render(f"Player: {player_score}", True, BLUE)
    ai_text = small_font.render(f"AI: {ai_score}", True, RED)
    screen.blit(player_text, (10, CELL_SIZE*3 + 10))
    screen.blit(ai_text, (WIDTH - 100, CELL_SIZE*3 + 10))

    # Draw restart button
    pygame.draw.rect(screen, GREEN, (WIDTH//2 - 60, CELL_SIZE*3 + 50, 120, 40))
    restart_text = small_font.render("Restart", True, WHITE)
    screen.blit(restart_text, (WIDTH//2 - 40, CELL_SIZE*3 + 58))

def check_winner(b, player):
    win_combinations = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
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

def reset_game():
    global board, game_over, player_turn
    board = [" " for _ in range(9)]
    game_over = False
    player_turn = True

# Main game loop
player_turn = True
game_over = False

while True:
    draw_board()
    pygame.display.update()

    if not player_turn and not game_over:
        ai_move()
        if check_winner(board, "O"):
            game_over = True
            ai_score += 1
        elif is_draw(board):
            game_over = True
        player_turn = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            # Check restart button
            if WIDTH//2 - 60 <= x <= WIDTH//2 + 60 and CELL_SIZE*3 + 50 <= y <= CELL_SIZE*3 + 90:
                reset_game()
                continue

            # Player click
            if player_turn and not game_over and y < CELL_SIZE*3:
                col = x // CELL_SIZE
                row = y // CELL_SIZE
                idx = row * 3 + col
                if board[idx] == " ":
                    board[idx] = "X"
                    if check_winner(board, "X"):
                        game_over = True
                        player_score += 1
                    elif is_draw(board):
                        game_over = True
                    player_turn = False
