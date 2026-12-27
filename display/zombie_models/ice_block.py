"""A block of ice with a Yeti Imp frozen inside."""
import pygame
from display.zombie_models.shared import Look, dressed, line, nothing, rect, small

def draw(canvas, look):
    small(canvas, lambda whole, look: dressed(whole, look, suit="#E3EEF7", skin="#9CC4E0", trousers="#E3EEF7", dress=nothing, hat=nothing), Look(world=look.world), 0.72)
    ice = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    rect(ice, (150, 210, 240, 150), (24, 30, 152, 156), 16)
    for start, end in (((48, 60), (78, 42)), ((48, 88), (98, 54)), ((132, 164), (156, 140))):
        line(ice, (255, 255, 255, 210), start, end, 9)
    canvas.blit(ice, (0, 0))
    pygame.draw.rect(canvas, "#D6F1FF", (24, 30, 152, 156), 7, border_radius=16)
