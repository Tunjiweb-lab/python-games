import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
WHITE = (255, 255, 255)

# Clock
clock = pygame.time.Clock()
speed = 5

# Font
font = pygame.font.SysFont(None, 35)

def draw_snake(snake):
    for block in snake:
        pygame.draw.rect(screen, GREEN, pygame.Rect(block[0], block[1], CELL_SIZE, CELL_SIZE))

def draw_food(food):
    pygame.draw.rect(screen, RED, pygame.Rect(food[0], food[1], CELL_SIZE, CELL_SIZE))

def show_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

def main():
    # Snake setup
    snake = [[WIDTH//2, HEIGHT//2]]
    dx, dy = 0, 0

    # Food setup
    food = [random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE)]

    score = 0
    running = True

    while running:
        screen.fill(BLACK)

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and dx == 0:
                    dx, dy = -CELL_SIZE, 0
                if event.key == pygame.K_RIGHT and dx == 0:
                    dx, dy = CELL_SIZE, 0
                if event.key == pygame.K_UP and dy == 0:
                    dx, dy = 0, -CELL_SIZE
                if event.key == pygame.K_DOWN and dy == 0:
                    dx, dy = 0, CELL_SIZE

        # Move snake
        new_head = [snake[0][0] + dx, snake[0][1] + dy]
        snake.insert(0, new_head)

        # Check collision with food
        if snake[0] == food:
            score += 1
            food = [random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE)]
        else:
            snake.pop()

        # Check collisions with walls
        if (snake[0][0] < 0 or snake[0][0] >= WIDTH or
            snake[0][1] < 0 or snake[0][1] >= HEIGHT):
            print("Game Over!")
            pygame.time.delay(2000)
            running = False

        # Check collisions with itself
        for block in snake[1:]:
            if snake[0] == block:
                print("Game Over!")
                pygame.time.delay(2000)
                running = False

        # Draw everything
        draw_snake(snake)
        draw_food(food)
        show_score(score)

        pygame.display.update()
        clock.tick(speed)

if __name__ == "__main__":
    main()
