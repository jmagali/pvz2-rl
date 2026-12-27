"""Shapes and colours that several zombies use."""
import math
from importlib import import_module
from importlib.util import find_spec
from typing import NamedTuple
import pygame
from display.plant_models.shared import BLACK, draw_eyes

# One full walking or chewing movement is split into this many poses
POSES = 16

# Everything that changes how a zombie looks
class Look(NamedTuple):
    pose: int = 0           # From 0 to POSES - 1, to animate the walking and chewing
    eating: bool = False
    tint: str | None = None # One of TINTS, for what happened to it
    state: int = 0          # What its rules say, such as whether its torch is out
    world: str | None = None
    variant: int = 0        # 0 or 1, for zombies that come in two versions
    
    # Goes smoothly from 1 to -1 and back
    @property
    def swing(self):
        return math.cos(2 * math.pi * self.pose / POSES)

SKIN, SUIT, TROUSERS = "#B9C4AE", "#6B4A35", "#3E4A66"
# Colours of the skin, suit and trousers of a zombie, depending on what happened to it. They go before its own colours.
TINTS = {
    "frozen": ("#BFE6F5", "#6E9DB8", "#5A7FA6"),
    "chilled": ("#A9CBD6", "#5F6F80", "#465F85"),
    "poisoned": ("#B7A3D0", "#5C4A5E", "#4A3E66"),
    "charmed": ("#E3A6E8", "#8B4A9C", "#5E3A86")
}
METAL, METAL_DARK, WOOD, GOLD = "#9AA4AC", "#6C767E", "#8A5624", "#E8B93A"
FLAG_COLOUR = "#D8362A"

# The clothes of a world, or None if it has no file for them
def clothes_of(world):
    name = f"display.zombie_models.clothes.{world}"
    return import_module(name) if world and find_spec(name) else None

def polygon(canvas, colour, *points):
    pygame.draw.polygon(canvas, colour, points)

def line(canvas, colour, start, end, width):
    pygame.draw.line(canvas, colour, start, end, width)
    # Round ends, because pygame cuts thick lines off
    for point in (start, end):
        pygame.draw.circle(canvas, colour, point, width // 2)

def rect(canvas, colour, box, radius=0):
    pygame.draw.rect(canvas, colour, box, border_radius=radius)

def circle(canvas, colour, centre, radius):
    pygame.draw.circle(canvas, colour, centre, radius)

def ellipse(canvas, colour, box):
    pygame.draw.ellipse(canvas, colour, box)

# A black line inside a drawing, such as between a barrel and its hoops
def inner(canvas, *points, width=4):
    pygame.draw.lines(canvas, BLACK, False, points, width)

# The figure that most zombies share. The head is a circle of 33 around (98, 56), the body goes from (72, 84) to (128, 146) and
# the feet are at 182. "dress" and "hat" are functions(canvas, look) that draw over the body and the head. "arms" is "reach",
# "up" or None. Colours that are not given come from the clothes of its world.
def figure(canvas, look, suit=None, trousers=None, skin=None, dress=None, hat=None, arms="reach", legs=True, eyes=True):
    clothes = clothes_of(look.world)
    skin = skin or getattr(clothes, "SKIN", SKIN)
    suit = suit or getattr(clothes, "SUIT", SUIT)
    trousers = trousers or getattr(clothes, "TROUSERS", TROUSERS)
    if look.tint:
        skin, suit, trousers = TINTS[look.tint]
    
    swing = look.swing
    if legs:
        stride = 16 if look.eating else round(24 * swing)
        for hip, foot in ((88, 100 - stride), (112, 100 + stride)):
            pygame.draw.line(canvas, trousers, (hip, 130), (foot, 182), 18)
    rect(canvas, suit, (72, 84, 56, 62), 12)
    if dress:
        dress(canvas, look)
    # The arms reach forward, and swing while eating
    if arms == "reach":
        rect(canvas, skin, (34, 103 - round(7 * swing) if look.eating else 96, 62, 13), 6)
    elif arms == "up":
        line(canvas, skin, (84, 98), (46, 62), 13)
        line(canvas, skin, (118, 98), (146, 58), 13)
    circle(canvas, skin, (98, 56), 33)
    if eyes:
        draw_eyes(canvas, (80, 58, 13), (108, 58, 13), look=(-1, 0))
    if hat:
        hat(canvas, look)
    return skin

# Draws something else smaller, standing on the same ground
def small(canvas, draw, look, scale=0.64):
    whole = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    draw(whole, look)
    size = round(canvas.get_width() * scale)
    canvas.blit(pygame.transform.smoothscale(whole, (size, size)), ((canvas.get_width() - size) // 2, round(190 - 190 * scale)))

# An imp: a small zombie with a big head and big ears
def imp(canvas, look, suit=None, trousers=None, skin=None, dress=None, hat=None):
    def body(whole, look):
        ears = TINTS[look.tint][0] if look.tint else skin or getattr(clothes_of(look.world), "SKIN", SKIN)
        polygon(whole, ears, (68, 44), (68, 70), (40, 46))
        polygon(whole, ears, (128, 44), (128, 70), (156, 46))
        figure(whole, look, suit, trousers, skin, dress, hat)
    small(canvas, body, look)

# A gargantuar: a huge body with a small head. "weapon" is a function(canvas, look) that draws what it hits with, around
# (30, 60) while it lifts it. "back" draws the imp on its back, which is gone once the state is 1.
def gargantuar(canvas, look, suit=None, trousers=None, skin=None, dress=None, hat=None, weapon=None, back=None):
    clothes = clothes_of(look.world)
    skin, suit = skin or getattr(clothes, "SKIN", SKIN), suit or getattr(clothes, "SUIT", SUIT)
    trousers = trousers or getattr(clothes, "TROUSERS", TROUSERS)
    if look.tint:
        skin, suit, trousers = TINTS[look.tint]
    if back and look.state % 2 == 0:
        head = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
        back(head, Look(world=look.world))
        canvas.blit(pygame.transform.smoothscale(head, (110, 110)), (92, 2))
    stride = 8 if look.eating else round(14 * look.swing)
    for hip, foot in ((82, 82 - stride), (122, 122 + stride)):
        pygame.draw.line(canvas, trousers, (hip, 136), (foot, 184), 30)
    rect(canvas, suit, (44, 58, 116, 94), 34)
    if dress:
        dress(canvas, look)
    # It lifts its weapon and brings it down while it smashes
    lifted = look.eating and look.swing > 0
    if weapon:
        weapon(canvas, lifted)
    if lifted:
        line(canvas, skin, (66, 84), (34, 48), 22)
    else:
        line(canvas, skin, (62, 84), (34, 120), 22)
    line(canvas, skin, (146, 86), (160, 130), 22)
    circle(canvas, skin, (86, 48), 25)
    draw_eyes(canvas, (74, 50, 9), (94, 50, 9), look=(-1, 0))
    if hat:
        hat(canvas, look)

# A pole to smash with. "draw_end" draws what is on its end, at the given point.
def pole(canvas, lifted, colour=WOOD, width=16, draw_end=None):
    start, end = ((34, 48), (60, 4)) if lifted else ((34, 120), (6, 168))
    line(canvas, colour, start, end, width)
    if draw_end:
        draw_end(canvas, end)

# ---- Ordinary zombies ----

def cone(canvas):
    polygon(canvas, "#F07A1A", (66, 38), (130, 38), (98, 9))

def bucket(canvas):
    polygon(canvas, "#87919A", (64, 42), (132, 42), (122, 8), (74, 8))

def brain(canvas, x, y):
    for dx, dy, radius in ((-11, 0, 9), (0, -5, 10), (11, 1, 9), (0, 7, 9)):
        circle(canvas, "#F7B9C4", (x + dx, y + dy), radius)
    pygame.draw.line(canvas, "#C9657B", (x, y - 10), (x, y + 12), 3)

# A flag that the zombie holds behind its head, so that its face stays visible
def flag(canvas, look, skin, sign=brain, colour=FLAG_COLOUR):
    pygame.draw.line(canvas, WOOD, (142, 136), (142, 12), 9)
    # The loose end waves up and down
    end = round(5 * look.swing)
    polygon(canvas, colour, (142, 10), (194, 14 + end), (194, 62 + end), (142, 58))
    sign(canvas, 169, 34 + end // 2)
    pygame.draw.line(canvas, skin, (118, 98), (142, 114), 13)
    circle(canvas, skin, (142, 114), 10)

# A plain, conehead, buckethead or flag zombie in the clothes of its world
def ordinary(canvas, look, name):
    clothes = clothes_of(look.world)
    skin = figure(canvas, look, dress=getattr(clothes, "dress", None), hat=getattr(clothes, "hat", None))
    if name == "conehead":
        getattr(clothes, "cone", cone)(canvas)
    elif name == "buckethead":
        getattr(clothes, "bucket", bucket)(canvas)
    elif name == "flag":
        flag(canvas, look, skin, getattr(clothes, "flag", brain), getattr(clothes, "FLAG", FLAG_COLOUR))

# ---- Things that fly ----

# Returns an effect for Game.show: something that flies from the corner (x, y) by the width and height, in an arc. "arc" is how
# high that is and "width" how big the thing is, both in cells.
def thrown(draw, width=0.35, arc=0.8):
    def show(screen, box, size, strength):
        # Imported here, because renderer.py imports this file
        from display.renderer import make_model
        done = 1 - strength
        model = make_model(draw, round(width * size))
        place = box.left + box.width * done, box.top + box.height * done - arc * size * 4 * done * (1 - done)
        screen.blit(model, model.get_rect(center=place))
    return show

# A sun that is pulled in
def stolen_sun(canvas):
    circle(canvas, "#FFB21F", (100, 100), 78)
    circle(canvas, "#FFE04A", (100, 100), 54)

STOLEN_SUN = thrown(stolen_sun, 0.4, 0)

# Notes that float up, all over the box
def music(screen, box, size, strength):
    for i in range(max(round(box.width * box.height / size ** 2 * 1.5), 3)):
        x = box.left + (i * 0.618 % 1) * box.width
        y = box.top + ((i * 0.414 + 0.6 * strength) % 1) * box.height
        colour, unit = ("#FF6FC4", "#6FE3F0", "#FFE04A")[i % 3], size * 0.05
        pygame.draw.line(screen, colour, (x + unit, y), (x + unit, y - 4 * unit), max(round(unit / 2), 1))
        pygame.draw.circle(screen, colour, (x, y), unit * 1.2)

# ---- Special zombies ----

# A zombie in the clothes of its world, apart from what is given. "extra" and "on_head" are functions(canvas, look) that draw
# more over its clothes and its head.
def dressed(canvas, look, suit=None, trousers=None, skin=None, dress=None, hat=None, extra=None, on_head=None, arms="reach", legs=True):
    clothes = clothes_of(look.world)
    def body(canvas, look):
        for draw in (dress or getattr(clothes, "dress", None), extra):
            if draw:
                draw(canvas, look)
    def head(canvas, look):
        for draw in (hat or getattr(clothes, "hat", None), on_head):
            if draw:
                draw(canvas, look)
    return figure(canvas, look, suit, trousers, skin, body, head, arms, legs)

def nothing(canvas, look):
    pass

def eyes(canvas, y=58):
    draw_eyes(canvas, (80, y, 13), (108, y, 13), look=(-1, 0))

# One eye or two for a small animal, looking to the left
def eye(canvas, x, y, radius=9):
    draw_eyes(canvas, (x, y, radius), look=(-1, 0))

# A zombie with a much stronger flag than a Flag Zombie: it has two tails, and is on a longer pole
def rally(canvas, look):
    clothes = clothes_of(look.world)
    colour = getattr(clothes, "FLAG", FLAG_COLOUR)
    end = round(5 * look.swing)
    pygame.draw.line(canvas, WOOD, (142, 136), (142, 6), 9)
    polygon(canvas, colour, (142, 6), (198, 8 + end), (184, 38 + end), (198, 70 + end), (142, 66))
    getattr(clothes, "flag", brain)(canvas, 164, 36 + end // 2)
    # It runs, with a band across its chest
    skin = dressed(canvas, look, extra=lambda canvas, look: line(canvas, colour, (78, 90), (122, 138), 11))
    pygame.draw.line(canvas, skin, (118, 98), (142, 114), 13)
    circle(canvas, skin, (142, 114), 10)
