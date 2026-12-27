"""Drawings of the plants from Dark Ages."""
import pygame
from display.plant_models.shared import LEAF, SUN_COLOUR, draw_ball, draw_eyes, draw_mushroom

# "size" is how often it has grown
def draw_sun_shroom(canvas, size=0):
    scale = (0.6, 0.8, 1)[size]
    draw_mushroom(canvas, "#F2A81D", scale)
    for x, y, radius in ((-48, 112, 13), (2, 132, 15), (50, 112, 13)):
        pygame.draw.circle(canvas, "#FFE98A", (100 + x * scale, 180 - y * scale), radius * scale)

def draw_puff_shroom(canvas):
    draw_mushroom(canvas, "#A66BD4", 0.62, look=(1, 0))
    for x, y, radius in ((68, 114, 9), (102, 100, 10), (134, 114, 9)):
        pygame.draw.circle(canvas, "#DDBDF2", (x, y), radius)

# The fumes come out of the pipe on its right side
def draw_fume_shroom(canvas):
    pygame.draw.polygon(canvas, "#7A3FA8", [(118, 122), (172, 104), (172, 156), (118, 148)])
    pygame.draw.ellipse(canvas, "#D9BDF0", (160, 102, 26, 56))
    draw_mushroom(canvas, "#7A3FA8", 0.95, look=(1, 0))
    for x, y, radius in ((48, 82, 13), (92, 54, 16), (144, 72, 14)):
        pygame.draw.circle(canvas, "#C79BE8", (x, y), radius)

# A golden bean with a small sun on its sprout
def draw_sun_bean(canvas):
    pygame.draw.line(canvas, LEAF, (112, 70), (142, 44), 8)
    for i in range(8):
        pygame.draw.line(canvas, SUN_COLOUR, (146, 42), pygame.Vector2(146, 42) + pygame.Vector2(30, 0).rotate(i * 45), 7)
    pygame.draw.circle(canvas, SUN_COLOUR, (146, 42), 20)
    for x, y, radius in ((100, 88, 38), (80, 114, 40), (100, 138, 42)):
        pygame.draw.circle(canvas, "#F2A81D", (x, y), radius)
    pygame.draw.circle(canvas, "#FFD95C", (92, 74), 13)
    draw_eyes(canvas, (72, 112, 15), (104, 112, 15))

# "full" is 1 while there is still a bucket between its poles
def draw_magnet_shroom(canvas, full=0):
    if full:
        bucket = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
        draw_bucket(bucket)
        canvas.blit(pygame.transform.smoothscale(bucket, (76, 76)), (62, 6))
    pygame.draw.rect(canvas, "#EFE3C6", (66, 96, 68, 84), border_radius=26)
    pygame.draw.circle(canvas, "#D43A5E", (100, 58), 78, 32, draw_bottom_left=True, draw_bottom_right=True)
    for x in (22, 146):
        pygame.draw.rect(canvas, "#D43A5E", (x, 38, 32, 22))
        pygame.draw.rect(canvas, "#D5DADF", (x, 14, 32, 26))
    draw_eyes(canvas, (84, 138, 14), (116, 138, 14))

MODELS = {
    "sunshroom": draw_sun_shroom,
    "puffshroom": draw_puff_shroom,
    "fumeshroom": draw_fume_shroom,
    "sunbean": draw_sun_bean,
    "magnetshroom": draw_magnet_shroom
}

def draw_spore(canvas):
    draw_ball(canvas, "#B77BE0", "#EBD5FA")

# What Magnet-shroom pulls off a buckethead
def draw_bucket(canvas):
    pygame.draw.polygon(canvas, "#87919A", [(20, 160), (180, 160), (150, 40), (50, 40)])
    pygame.draw.polygon(canvas, "#B4BCC3", [(48, 146), (74, 146), (84, 54), (66, 54)])

SHOTS = {
    "puffshroom": (draw_spore, 0.17, False),
    "magnetshroom": (draw_bucket, 0.36, True)
}
