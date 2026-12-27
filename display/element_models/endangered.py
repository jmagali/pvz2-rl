import pygame

NAME = "Save our seeds!"
ABOUT = "The endangered plants must survive."
LOST = "THE ZOMBIES ATE YOUR PLANT!"

# A frame of black and yellow stripes around each of them
def draw(screen, game, size, progress, left):
    edge = max(size // 12, 2)
    for plant in game.endangered:
        tile = pygame.Surface((size, size), pygame.SRCALPHA)
        tile.fill("#F2C21A")
        for x in range(-size, size, 4 * edge):
            pygame.draw.polygon(tile, "#231A12", ((x, size), (x + size, 0), (x + size + 2 * edge, 0), (x + 2 * edge, size)))
        tile.fill((0, 0, 0, 0), (edge, edge, size - 2 * edge, size - 2 * edge))
        screen.blit(tile, (left + plant.col * size, plant.row * size))
