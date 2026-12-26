import pygame

class Piece:
    def __init__(self, shape, color, x, y):
        self.shape = shape
        self.color = color
        self.size = 30
        self.x = x          
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def draw(self, screen, size=30):
        for col, row in self.shape:
            rect = pygame.Rect((self.x + col) * size, (self.y + row) * size, size, size)
            pygame.draw.rect(screen, self.color, rect)
        self.size = size

    def rotate(self):
        turned = [(-row, col) for col, row in self.shape]
        min_col = min(c for c, r in turned)
        min_row = min(r for c, r in turned)
        return [(c - min_col, r - min_row) for c, r in turned]

    def remove(self, screen, color):
        for col, row in self.shape:
            rect = pygame.Rect((self.x + col) * self.size, (self.y + row) * self.size, self.size, self.size)
            pygame.draw.rect(screen, color, rect)