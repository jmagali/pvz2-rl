import pygame

NAME = "Protect the flowers!"
ABOUT = "Don't let the zombies trample the flowers."
LOST = "THE FLOWERS WERE TRAMPLED!"

def draw(screen, game, size, progress, left):
    x = left + game.level["flowers"] * size
    for i in range(game.rows * 3):
        middle = pygame.Vector2(x, (i + 0.5) * size / 3)
        petal = size * 0.055
        pygame.draw.line(screen, "#2F6B2A", middle, middle + (0, size * 0.14), max(size // 32, 1))
        for angle in range(0, 360, 72):
            spot = middle + pygame.Vector2(petal * 1.25, 0).rotate(angle)
            pygame.draw.circle(screen, "#2B1B0D", spot, petal + max(size // 64, 1))
        for angle in range(0, 360, 72):
            pygame.draw.circle(screen, ("#F27BB0", "#FFFFFF", "#F6C644")[i % 3], middle + pygame.Vector2(petal * 1.25, 0).rotate(angle), petal)
        pygame.draw.circle(screen, "#E08A1E", middle, petal * 0.9)
