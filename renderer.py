import pygame

LAWN_ONE = pygame.Color("#8DB63A")
LAWN_TWO = pygame.Color("#6E9A2C")

def human_renderer(screen, rows, cols, size):
    for r in range(rows):
        for c in range(cols):
            cell = pygame.Rect(c * size, r * size, size, size)
            
            # To select the colour
            if (r + c) % 2 == 0:
                pygame.draw.rect(screen, LAWN_ONE, cell)
            else:
                pygame.draw.rect(screen, LAWN_TWO, cell)
                
    pygame.display.flip()
    pygame.event.pump()
