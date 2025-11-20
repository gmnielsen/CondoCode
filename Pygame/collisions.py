import pygame as py

# Initialize Pygame
py.init()
screen = py.display.set_mode((800, 600))
clock = py.time.Clock()
# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
# Player and obstacle setup
player = py.Rect(100, 100, 50, 50)
obstacle = py.Rect(300, 200, 200, 150)
# Movement variables
velocity = py.Vector2(0, 0)
speed = 5
# Main game loop
running = True
while running:
    # Event handling
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
        if event.type == py.MOUSEBUTTONDOWN:
            running = False
    # Handle input
    keys = py.key.get_pressed()
    velocity.x = (keys[py.K_RIGHT] - keys[py.K_LEFT]) * speed
    velocity.y = (keys[py.K_DOWN] - keys[py.K_UP]) * speed
    # Move player and handle collisions
    player.x += velocity.x
    if player.colliderect(obstacle):
        if velocity.x > 0:  # Moving right
            player.right = obstacle.left
        elif velocity.x < 0:  # Moving left
            player.left = obstacle.right

    player.y += velocity.y
    if player.colliderect(obstacle):
        if velocity.y > 0:  # Moving down
            player.bottom = obstacle.top
        elif velocity.y < 0:  # Moving up
            player.top = obstacle.bottom
    # Drawing
    screen.fill(WHITE)
    py.draw.rect(screen, RED, player)
    py.draw.rect(screen, BLUE, obstacle)
    py.display.flip()
    clock.tick(60)
# Quit Pygame
py.quit()