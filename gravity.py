import pygame
import math

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRAVITY = 9.8  # m/s^2 (scaled for pixels)
FPS = 60
RADIUS = 30
BOUNCE_COEFFICIENT = 0.7  # Energy loss on bounce

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Gravity Simulation with Bounce")
clock = pygame.time.Clock()

# Initial state
x, y = SCREEN_WIDTH // 2, 50
v = 0
running = True

while running:
    dt = clock.tick(FPS) / 1000.0  # Delta time in seconds

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Physics update
    v += GRAVITY * 100 * dt  # Scale gravity for visual effect (980 pixels/s^2)
    y += v * dt

    # Collision with bottom
    if y > SCREEN_HEIGHT - RADIUS:
        y = SCREEN_HEIGHT - RADIUS
        v = -v * BOUNCE_COEFFICIENT  # Reverse velocity and apply damping
        
        # Threshold to stop the ball when it's barely moving
        if abs(v) < 20:
            v = 0

    # Rendering
    screen.fill((20, 20, 40))
    color = (220, 60, 60)
    pygame.draw.circle(screen, color, (int(x), int(y)), RADIUS)
    pygame.display.flip()

pygame.quit()
