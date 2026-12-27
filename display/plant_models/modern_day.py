"""Drawings of the plants from Modern Day."""
import pygame
from display.plant_models.shared import draw_ball, draw_eyes, draw_mushroom, draw_pult_arm, draw_stem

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

def draw_dusk_lobber(canvas):
    draw_pult_arm(canvas, "#F2865E")
    # A bulb with the colours of the sky after sunset, in layers
    pygame.draw.ellipse(canvas, "#F2865E", (46, 62, 124, 118))
    pygame.draw.ellipse(canvas, "#B0508A", (56, 62, 104, 118))
    pygame.draw.ellipse(canvas, "#3C3470", (68, 62, 80, 118))
    for x in (92, 108, 124):
        pygame.draw.polygon(canvas, "#6A5AA8", [(x - 9, 70), (x + 9, 70), (x + (x - 108) // 2, 34)])
    draw_eyes(canvas, (92, 104, 15), (124, 104, 15), look=(1, 0))

def draw_grimrose(canvas):
    pygame.draw.line(canvas, "#3D4A3A", (100, 184), (100, 100), 13)
    for y, side in ((134, -1), (148, 1), (164, -1)):
        pygame.draw.polygon(canvas, "#3D4A3A", [(100, y - 9), (100, y + 9), (100 + side * 26, y - 6)])
    pygame.draw.ellipse(canvas, "#56694F", (108, 156, 58, 24))
    for x, y in ((58, 74), (142, 74), (78, 108), (122, 108), (76, 42), (124, 42)):
        pygame.draw.circle(canvas, "#6E1F3E", (x, y), 29)
    pygame.draw.circle(canvas, "#94304F", (100, 76), 43)
    pygame.draw.arc(canvas, "#6E1F3E", (76, 32, 48, 34), 0.3, 4.6, 7)
    draw_eyes(canvas, (83, 82, 15), (117, 82, 15))

MODELS = {
    "moonflower": draw_moonflower,
    "nightshade": draw_nightshade,
    "shadowshroom": draw_shadow_shroom,
    "dusklobber": draw_dusk_lobber,
    "grimrose": draw_grimrose
}

def draw_thrown_leaf(canvas):
    pygame.draw.polygon(canvas, "#7A5BA8", [(12, 100), (70, 48), (188, 100), (70, 152)])
    pygame.draw.line(canvas, "#B9A2E0", (30, 100), (160, 100), 10)

def draw_dusk_ball(canvas):
    draw_ball(canvas, "#3C3470", "#F2865E")

SHOTS = {
    "nightshade": (draw_thrown_leaf, 0.34, True),
    "dusklobber": (draw_dusk_ball, 0.26, False)
}
