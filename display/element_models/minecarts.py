import pygame

ABOUT = "Plants on rails only go in the minecart, which moves up and down."

def draw_rail(canvas):
    pygame.draw.rect(canvas, "#8A6A45", (30, 0, 140, 200))
    for y in (10, 60, 110, 160):
        pygame.draw.rect(canvas, "#5A3D22", (22, y, 156, 26), border_radius=5)
    for x in (48, 136):
        pygame.draw.rect(canvas, "#6E7681", (x, 0, 16, 200))
        pygame.draw.rect(canvas, "#B9C2CC", (x + 3, 0, 5, 200))

def draw_cart(canvas):
    draw_rail(canvas)
    pygame.draw.rect(canvas, "#23272D", (14, 34, 172, 150), border_radius=20)
    pygame.draw.rect(canvas, "#7C5230", (22, 42, 156, 134), border_radius=14)
    pygame.draw.rect(canvas, "#A06C3E", (36, 56, 128, 106), border_radius=8)
    for x in (68, 100, 132):
        pygame.draw.line(canvas, "#7C5230", (x, 58), (x, 160), 4)

TILES = {"rail": draw_rail, "cart": draw_cart}
