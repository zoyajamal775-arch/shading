import pygame
import sys

pygame.init()

# Window size
WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animated Blue Gradient")

clock = pygame.time.Clock()
offset = 0  # animation offset

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw animated gradient
    for y in range(HEIGHT):
        blue = 255 - ((y + offset) % HEIGHT) * 155 // HEIGHT
        color = (0, 0, blue)
        pygame.draw.line(screen, color, (0, y), (WIDTH, y))

    offset += 1  # move gradient
    pygame.display.update()
    clock.tick(60)  # smooth animation

pygame.quit()
sys.exit()
