"""Chicken Wrangler Zombie: chickens are tied to his whole body. The state says that they are gone."""
from display.zombie_models.shared import BLACK, METAL_DARK, circle, dressed, ellipse, line, polygon

def small_chicken(canvas, x, y):
    ellipse(canvas, "#F6F2E4", (x - 14, y - 9, 30, 22))
    circle(canvas, "#F6F2E4", (x - 11, y - 11), 8)
    circle(canvas, "#D8362A", (x - 10, y - 19), 4)
    polygon(canvas, "#F2A53A", (x - 18, y - 13), (x - 18, y - 7), (x - 26, y - 9))
    circle(canvas, BLACK, (x - 13, y - 12), 2)

def draw(canvas, look):
    dressed(canvas, look)
    if not look.state:
        for x, y in ((82, 104), (116, 112), (88, 134), (122, 146), (112, 22)):
            small_chicken(canvas, x, y)
        line(canvas, METAL_DARK, (74, 94), (126, 126), 3)
