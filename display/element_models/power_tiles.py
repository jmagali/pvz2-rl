import pygame

ABOUT = "Power tiles share plant food with tiles of the same symbol."

def tile(colour, symbol):
    def draw(canvas):
        pygame.draw.rect(canvas, "#27324A", (14, 14, 172, 172), border_radius=26)
        pygame.draw.rect(canvas, colour, (14, 14, 172, 172), 9, border_radius=26)
        symbol(canvas, colour)
    return draw

def cross(canvas, colour):
    for a, b in (((60, 60), (140, 140)), ((140, 60), (60, 140))):
        pygame.draw.line(canvas, colour, a, b, 22)

def plus(canvas, colour):
    pygame.draw.rect(canvas, colour, (90, 48, 20, 104))
    pygame.draw.rect(canvas, colour, (48, 90, 104, 20))

TILES = {
    "cross": tile("#5BE05B", cross),
    "plus": tile("#4FD3EE", plus),
    "circle": tile("#B565E8", lambda canvas, colour: pygame.draw.circle(canvas, colour, (100, 100), 48, 18)),
    "triangle": tile("#F2E14B", lambda canvas, colour: pygame.draw.polygon(canvas, colour, ((100, 50), (152, 142), (48, 142)), 16)),
    "square": tile("#F0503C", lambda canvas, colour: pygame.draw.rect(canvas, colour, (54, 54, 92, 92), 16))
}
