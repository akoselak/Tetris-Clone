import pygame
from Piece import *
import random
# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

tspin_offset = [(0, 0), (1, 0), (2, 0), (1, 1)]
square_offset = [(0, 0), (1, 0), (0, 1), (1, 1)]
line_offset = [(0, 0), (0, 1), (0, 2), (0, 3)]
lsnake_offset = [(0, 0), (0, 1), (1, 1), (1, 2)]
rsnake_offset = [(0, 0), (0, 1), (-1, 1), (-1, 2)]
lgun_offset = [(0, 0), (1, 0), (2, 0), (2, 1)]
rgun_offset = [(0, 0), (1, 0), (2, 0), (0, 1)]

offset = [tspin_offset, square_offset, line_offset, lsnake_offset, 
lsnake_offset, rsnake_offset, lgun_offset, rgun_offset]
x = 3
y = 0
obj = offset[0]
held = False
shape = Piece(obj, (0, 0, 0), x, y)  # create once, before the loop

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                shape.move(0, -1)
            elif event.key == pygame.K_s:
                shape.move(0, 1)
            elif event.key == pygame.K_a:
                shape.move(-1, 0)
            elif event.key == pygame.K_d:
                shape.move(1, 0)
            elif event.key == pygame.K_p:
                shape.shape = shape.rotate()

    screen.fill("purple")
    pygame.draw.line(screen, (60, 179, 113), (640, 0), (640, 720), 5)
    shape.draw(screen, 20)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()