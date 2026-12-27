"""Drawings of the plants from Modern Day."""
import pygame
from display.plant_models.shared import draw_eyes, draw_mushroom, draw_stem

def draw_moonflower(canvas):
    draw_stem(canvas)
    for angle in range(-90, 270, 60):
        tip = pygame.Vector2(44, 0).rotate(angle) + (100, 80)
        pygame.draw.circle(canvas, "#C7D3F7", tip, 27)
    pygame.draw.circle(canvas, "#3B4A8C", (100, 80), 40)
    # A crescent moon above its eyes
    pygame.draw.circle(canvas, "#FFF3B8", (100, 58), 13)
    pygame.draw.circle(canvas, "#3B4A8C", (106, 54), 11)
    draw_eyes(canvas, (84, 88, 14), (116, 88, 14))

# "missing" is how many of its three leaves are used up
def draw_nightshade(canvas, missing=0):
    pygame.draw.line(canvas, "#4B3A66", (100, 182), (100, 104), 12)
    for x, tip in ((100, (178, 122)), (100, (22, 122)), (104, (160, 158)))[:3 - missing]:
        pygame.draw.polygon(canvas, "#7A5BA8", [(x, 160), ((x + tip[0]) // 2, tip[1] - 14), tip, ((x + tip[0]) // 2 + 6, tip[1] + 26)])
    # A flower that hangs open, with a dark berry in the middle
    for angle in range(-90, 270, 72):
        petal = [pygame.Vector2(66, 0), pygame.Vector2(26, -24), pygame.Vector2(26, 24)]
        pygame.draw.polygon(canvas, "#B9A2E0", [point.rotate(angle) + (100, 78) for point in petal])
    pygame.draw.circle(canvas, "#33224F", (100, 78), 38)
    draw_eyes(canvas, (84, 76, 14), (116, 76, 14), look=(1, 0))

def draw_shadow_shroom(canvas):
    draw_mushroom(canvas, "#4A3A78", 0.9, "#B7A9CF")
    # A cap that ends in a bent tip, with a drop of poison at the end
    pygame.draw.polygon(canvas, "#4A3A78", [(52, 66), (104, 14), (158, 36), (128, 48), (152, 78)])
    pygame.draw.circle(canvas, "#9BE36A", (160, 46), 11)
    for x, y, radius in ((62, 86, 9), (92, 60, 11), (130, 82, 8)):
        pygame.draw.circle(canvas, "#9BE36A", (x, y), radius)

MODELS = {
    "moonflower": draw_moonflower,
    "nightshade": draw_nightshade,
    "shadowshroom": draw_shadow_shroom
}

def draw_thrown_leaf(canvas):
    pygame.draw.polygon(canvas, "#7A5BA8", [(12, 100), (70, 48), (188, 100), (70, 152)])
    pygame.draw.line(canvas, "#B9A2E0", (30, 100), (160, 100), 10)

SHOTS = {
    "nightshade": (draw_thrown_leaf, 0.34, True)
}
