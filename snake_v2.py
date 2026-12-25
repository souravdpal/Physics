import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake Game – Version 2')

# Colors
BG_COLOR = (30, 30, 30)
SNAKE_COLOR = (0, 255, 0)
FOOD_COLOR = (255, 0, 0)
TEXT_COLOR = (255, 255, 255)

# Game settings
BLOCK_SIZE = 20
initial_speed = 10
font = pygame.font.SysFont('arial', 24)

def draw_block(pos, color):
    rect = pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE)
    pygame.draw.rect(screen, color, rect)

def show_score(score):
    txt = font.render(f'Score: {score}', True, TEXT_COLOR)
    screen.blit(txt, (10, 10))

def game_over_screen(score):
    screen.fill(BG_COLOR)
    over_text = font.render('Game Over', True, TEXT_COLOR)
    score_text = font.render(f'Final Score: {score}', True, TEXT_COLOR)
    restart_text = font.render('Press R to Restart or Q to Quit', True, TEXT_COLOR)
    screen.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//3))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//3 + 40))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//3 + 80))
    pygame.display.flip()

def main():
    clock = pygame.time.Clock()
    snake = [(WIDTH//2, HEIGHT//2)]
    direction = (BLOCK_SIZE, 0)  # start moving right
    food = (random.randrange(0, WIDTH // BLOCK_SIZE) * BLOCK_SIZE,
            random.randrange(0, HEIGHT // BLOCK_SIZE) * BLOCK_SIZE)
    speed = initial_speed
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction[1] == 0:
                    direction = (0, -BLOCK_SIZE)
                elif event.key == pygame.K_DOWN and direction[1] == 0:
                    direction = (0, BLOCK_SIZE)
                elif event.key == pygame.K_LEFT and direction[0] == 0:
                    direction = (-BLOCK_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction[0] == 0:
                    direction = (BLOCK_SIZE, 0)

        # Move snake
        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        snake.insert(0, new_head)

        # Check collisions with walls
        if (new_head[0] < 0 or new_head[0] >= WIDTH or
                new_head[1] < 0 or new_head[1] >= HEIGHT):
            game_over_screen(score)
            # Wait for restart or quit
            while True:
                for ev in pygame.event.get():
                    if ev.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if ev.type == pygame.KEYDOWN:
                        if ev.key == pygame.K_r:
                            main()
                        if ev.key == pygame.K_q:
                            pygame.quit()
                            sys.exit()

        # Check collision with self
        if new_head in snake[1:]:
            game_over_screen(score)
            while True:
                for ev in pygame.event.get():
                    if ev.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if ev.type == pygame.KEYDOWN:
                        if ev.key == pygame.K_r:
                            main()
                        if ev.key == pygame.K_q:
                            pygame.quit()
                            sys.exit()

        # Check if food eaten
        if new_head == food:
            score += 1
            speed = min(30, speed + 0.5)  # increase speed gradually
            food = (random.randrange(0, WIDTH // BLOCK_SIZE) * BLOCK_SIZE,
                    random.randrange(0, HEIGHT // BLOCK_SIZE) * BLOCK_SIZE)
        else:
            snake.pop()  # remove tail segment

        # Draw everything
        screen.fill(BG_COLOR)
        draw_block(food, FOOD_COLOR)
        for segment in snake:
            draw_block(segment, SNAKE_COLOR)
        show_score(score)
        pygame.display.update()
        clock.tick(speed)

if __name__ == '__main__':
    main()
