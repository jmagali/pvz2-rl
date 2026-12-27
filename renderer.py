import math
import random
from collections import Counter
from functools import lru_cache
import pygame
from game import CHOOSING, PLAYING, SEED_SLOTS, WON
from pieces import MOWER_SPEED, MOWER_WIDTH, NORMAL_SUN, SUN_FALL, SUN_FLY, SUN_POP, TICK_SECONDS, ZOMBIE_WIDTH, to_ticks

LAWN_ONE = pygame.Color("#8DB63A")
LAWN_TWO = pygame.Color("#6E9A2C")
SIDEBAR_COLOUR = pygame.Color("#5A3A1E")
CARD_COLOUR = pygame.Color("#E8D9A8")
TEXT_LIGHT = pygame.Color("#FFF6D6")
TEXT_DARK = pygame.Color("#33220F")
SUN_COLOUR = pygame.Color("#FFD42A")
LEAF = pygame.Color("#2F6B22")
PEA_GREEN = pygame.Color("#A4E34F")
BLACK = pygame.Color("#1B1B1B")
WHITE = pygame.Color("#FFFFFF")

# The bar to the left of the lawn, from top to bottom:
# sun, seed packets, shovel, who is playing, time, speed buttons
SIDEBAR_WIDTH = 160
# Between the bar and the lawn, where the lawn mowers wait
MOWER_STRIP = 72
LAWN_LEFT = SIDEBAR_WIDTH + MOWER_STRIP
STRIP_COLOUR = pygame.Color("#B9A77C")
SUN_COUNTER = (36, 34)
# Seed slots without a plant are drawn empty
SLOT_COLOUR = pygame.Color("#432A14")
CARD_TOP = 68
CARD_HEIGHT = 50
CARD_GAP = 4

# Stands for the shovel when a person picks it up instead of a plant
SHOVEL = "shovel"

# Border around a cell where the AI just removed a plant
REMOVED_COLOUR = pygame.Color("#E5281E")
REMOVED_MILLISECONDS = 500

# Keys 1 to 8 pick these in order
SPEEDS = (1, 2, 3, 4, 10, 25, 50, 100)
SPEEDS_PER_ROW = 4

# One full walking or chewing movement takes this many seconds, split into this many poses
CYCLE_SECONDS = 0.8
POSES = 16

# How long a sun lies still before it is collected for the AI, in seconds
SUN_REST = 0.8
# How close to the middle of a sun the mouse has to be to pick it up, in cells
SUN_REACH = 0.35

# Models are drawn on a 200 x 200 canvas, then shrunk, which smooths their edges
CANVAS = 200

# Thickness of the black outline: on that canvas for models, and in pixels for boxes
MODEL_OUTLINE = 6
BOX_OUTLINE = 2

# Cute eyes: mostly pupil, with a big and a small glint. Each eye is (x, y, radius).
# "look" moves the pupils, for example to the left with (-1, 0).
def draw_eyes(canvas, *eyes, look=(0, 0)):
    for x, y, radius in eyes:
        centre = pygame.Vector2(x, y)
        pygame.draw.circle(canvas, BLACK, centre, radius + 3)
        pygame.draw.circle(canvas, WHITE, centre, radius)
        pupil = centre + pygame.Vector2(look) * radius * 0.18
        pygame.draw.circle(canvas, BLACK, pupil, radius * 0.8)
        pygame.draw.circle(canvas, WHITE, pupil + pygame.Vector2(-0.28, -0.32) * radius, radius * 0.3)
        pygame.draw.circle(canvas, WHITE, pupil + pygame.Vector2(0.3, 0.32) * radius, radius * 0.14)

def draw_sun(canvas):
    centre = pygame.Vector2(100, 100)
    for i in range(8):
        tip = pygame.Vector2(94, 0).rotate(i * 45)
        side = pygame.Vector2(62, 0)
        pygame.draw.polygon(canvas, SUN_COLOUR, [centre + tip, centre + side.rotate(i * 45 - 16), centre + side.rotate(i * 45 + 16)])
    pygame.draw.circle(canvas, SUN_COLOUR, centre, 54)

def draw_stem(canvas):
    pygame.draw.rect(canvas, LEAF, (94, 100, 12, 80))
    pygame.draw.ellipse(canvas, LEAF, (52, 158, 96, 24))

def draw_peashooter(canvas):
    draw_stem(canvas)
    pygame.draw.rect(canvas, PEA_GREEN, (100, 58, 74, 40))
    pygame.draw.rect(canvas, LEAF, (164, 52, 14, 52), border_radius=5)
    pygame.draw.circle(canvas, PEA_GREEN, (94, 78), 46)
    draw_eyes(canvas, (82, 66, 15), (116, 66, 15), look=(1, 0))

def draw_pea_head(canvas, centre, size):
    x, y = centre
    pygame.draw.rect(canvas, PEA_GREEN, (x, y - 18 * size, 74 * size, 38 * size))
    pygame.draw.rect(canvas, LEAF, (x + 66 * size, y - 25 * size, 14 * size, 52 * size), border_radius=4)
    pygame.draw.circle(canvas, PEA_GREEN, centre, 44 * size)
    draw_eyes(canvas, (x - 13 * size, y - 11 * size, 15 * size), (x + 19 * size, y - 11 * size, 15 * size), look=(1, 0))

def draw_threepeater(canvas):
    for x, y in ((104, 38), (62, 82), (116, 112)):
        pygame.draw.line(canvas, LEAF, (96, 172), (x, y), 11)
    pygame.draw.ellipse(canvas, LEAF, (48, 160, 96, 24))
    for centre in ((104, 38), (62, 82), (116, 116)):
        draw_pea_head(canvas, centre, 0.68)

def draw_kernel_pult(canvas):
    # The arm with its basket reaches back over its head
    pygame.draw.line(canvas, LEAF, (104, 150), (40, 62), 12)
    pygame.draw.ellipse(canvas, "#8A5624", (12, 36, 58, 34))
    pygame.draw.circle(canvas, SUN_COLOUR, (41, 38), 13)
    pygame.draw.ellipse(canvas, SUN_COLOUR, (66, 40, 80, 132))
    for y in range(66, 160, 22):
        pygame.draw.line(canvas, "#DDA31A", (76, y), (136, y), 4)
    pygame.draw.polygon(canvas, "#5FA83A", [(58, 96), (106, 182), (54, 178)])
    pygame.draw.polygon(canvas, "#5FA83A", [(154, 96), (106, 182), (158, 178)])
    draw_eyes(canvas, (92, 84, 15), (124, 84, 15), look=(1, 0))

def draw_snapdragon(canvas):
    draw_stem(canvas)
    for angle in (150, 185, 220, 255):
        pygame.draw.circle(canvas, "#C9302C", pygame.Vector2(88, 80) + pygame.Vector2(46, 0).rotate(angle), 20)
    pygame.draw.circle(canvas, "#F0652F", (88, 80), 46)
    pygame.draw.polygon(canvas, "#F0652F", [(100, 46), (182, 62), (176, 84), (100, 92)])
    pygame.draw.polygon(canvas, "#F7B23B", [(98, 94), (164, 100), (150, 120), (92, 124)])
    draw_eyes(canvas, (78, 66, 15), (112, 66, 15), look=(1, 0))

def draw_spikes(canvas, colour, height):
    for x in range(30, 171, 28):
        pygame.draw.polygon(canvas, colour, [(x - 13, 156), (x + 13, 156), (x, 156 - height)])

def draw_spikeweed(canvas):
    draw_spikes(canvas, "#C9D3A2", 46)
    pygame.draw.rect(canvas, "#5E8F3A", (16, 142, 168, 40), border_radius=18)
    draw_eyes(canvas, (84, 160, 13), (116, 160, 13))

def draw_spikerock(canvas):
    draw_spikes(canvas, "#D5DADF", 70)
    pygame.draw.polygon(canvas, "#7B848C", [(10, 184), (20, 140), (60, 128), (140, 128), (180, 140), (190, 184)])
    draw_eyes(canvas, (82, 156, 15), (118, 156, 15))

# "asleep" is 1 while it recovers from throwing a zombie back
def draw_spring_bean(canvas, asleep=0):
    for y in (178, 164, 150):
        pygame.draw.ellipse(canvas, "#8A949C", (68, y - 8, 64, 14), 6)
    top = 92 if asleep else 70
    pygame.draw.ellipse(canvas, "#7CC24A", (52, top, 96, 146 - top + 6))
    if asleep:
        for x in (82, 118):
            pygame.draw.arc(canvas, BLACK, (x - 13, 104, 26, 20), math.pi, 2 * math.pi, 5)
    else:
        draw_eyes(canvas, (83, 102, 16), (117, 102, 16))

def draw_cherry_bomb(canvas):
    pygame.draw.line(canvas, LEAF, (62, 110), (104, 34), 9)
    pygame.draw.line(canvas, LEAF, (140, 116), (104, 34), 9)
    pygame.draw.ellipse(canvas, LEAF, (100, 22, 58, 26))
    for x, y in ((60, 126), (142, 132)):
        pygame.draw.circle(canvas, "#D8242C", (x, y), 42)
        draw_eyes(canvas, (x - 14, y - 6, 13), (x + 14, y - 6, 13))

# "empty" is 1 while it reloads
def draw_coconut_cannon(canvas, empty=0):
    pygame.draw.ellipse(canvas, LEAF, (30, 150, 140, 34))
    pygame.draw.polygon(canvas, "#8A5A30", [(34, 84), (150, 66), (150, 146), (34, 150)])
    pygame.draw.circle(canvas, "#8A5A30", (46, 118), 36)
    pygame.draw.ellipse(canvas, "#5E3A1C", (132, 62, 40, 88))
    if not empty:
        pygame.draw.circle(canvas, "#B98A55", (156, 106), 24)
    draw_eyes(canvas, (62, 104, 15), (96, 104, 15), look=(1, 0))

def draw_blast(canvas):
    for radius, colour in ((96, "#E8452A"), (74, "#F7922E"), (48, "#FFE27A")):
        for i in range(8):
            pygame.draw.circle(canvas, colour, pygame.Vector2(100, 100) + pygame.Vector2(radius * 0.62, 0).rotate(i * 45), radius * 0.36)
        pygame.draw.circle(canvas, colour, (100, 100), radius * 0.7)

# These are drawn over one tile, and repeated for every tile an attack covers
def draw_flames(canvas):
    for x, y, radius in ((44, 100, 40), (110, 78, 46), (150, 124, 44)):
        pygame.draw.circle(canvas, "#F0562A", (x, y), radius)
    for x, y, radius in ((40, 100, 20), (106, 82, 25), (148, 122, 22)):
        pygame.draw.circle(canvas, "#FFC63B", (x, y), radius)

def draw_gas(canvas):
    for x, y, radius in ((56, 84, 44), (128, 66, 42), (150, 130, 42), (78, 138, 46), (104, 100, 40)):
        pygame.draw.circle(canvas, "#B9D65A", (x, y), radius)
    for x, y, radius in ((60, 78, 20), (132, 70, 18), (100, 132, 22)):
        pygame.draw.circle(canvas, "#DDEE9C", (x, y), radius)

def draw_star(canvas):
    points = [pygame.Vector2(0, -90 if i % 2 == 0 else -40).rotate(i * 36) + (100, 100) for i in range(10)]
    pygame.draw.polygon(canvas, SUN_COLOUR, points)

def draw_butter(canvas):
    pygame.draw.polygon(canvas, "#FFE88A", [(40, 120), (70, 70), (170, 70), (150, 120)])
    pygame.draw.rect(canvas, "#F7D34A", (40, 118, 110, 34))

# A peashooter with a leaf at the back of its head and angry brows
def draw_repeater(canvas):
    pygame.draw.polygon(canvas, LEAF, [(60, 62), (14, 40), (30, 74), (12, 100), (60, 96)])
    draw_peashooter(canvas)
    pygame.draw.line(canvas, LEAF, (64, 42), (94, 54), 9)
    pygame.draw.line(canvas, LEAF, (134, 42), (104, 54), 9)

def draw_flower_head(canvas, centre, size):
    centre = pygame.Vector2(centre)
    for i in range(8):
        pygame.draw.circle(canvas, SUN_COLOUR, centre + pygame.Vector2(42 * size, 0).rotate(i * 45), 20 * size)
    pygame.draw.circle(canvas, "#7A4A1C", centre, 34 * size)
    draw_eyes(canvas, (centre.x - 15 * size, centre.y - 3, 13 * size), (centre.x + 15 * size, centre.y - 3, 13 * size))

def draw_sunflower(canvas):
    draw_stem(canvas)
    draw_flower_head(canvas, (100, 78), 1)

def draw_twin_sunflower(canvas):
    pygame.draw.line(canvas, LEAF, (100, 170), (56, 84), 12)
    pygame.draw.line(canvas, LEAF, (100, 170), (146, 100), 12)
    pygame.draw.ellipse(canvas, LEAF, (52, 158, 96, 24))
    draw_flower_head(canvas, (56, 66), 0.75)
    draw_flower_head(canvas, (144, 92), 0.75)

# The shape of the boomerangs too, which is also the petals of the Bloomerang
def draw_boomerang(canvas):
    pygame.draw.lines(canvas, "#E8752A", False, [(50, 30), (130, 100), (50, 170)], 44)
    for point in ((50, 30), (130, 100), (50, 170)):
        pygame.draw.circle(canvas, "#E8752A", point, 22)
    pygame.draw.lines(canvas, "#FFD08A", False, [(54, 42), (118, 100), (54, 158)], 10)

def draw_bloomerang(canvas):
    draw_stem(canvas)
    centre = pygame.Vector2(100, 90)
    for i in range(5):
        tip = centre + pygame.Vector2(66, 0).rotate(i * 72 - 90)
        pygame.draw.line(canvas, "#E8752A", centre, tip, 26)
        pygame.draw.circle(canvas, "#E8752A", tip, 13)
    pygame.draw.circle(canvas, "#F6C445", centre, 38)
    draw_eyes(canvas, (86, 88, 15), (118, 88, 15), look=(1, 0))

# "punch" is 1 while it hits something to the right, -1 to the left, and 0 while it waits
def draw_bonk_choy(canvas, punch=0):
    for x, angle in ((62, -28), (100, 0), (138, 28)):
        leaf = pygame.Vector2(0, -58).rotate(angle)
        pygame.draw.line(canvas, "#3F8F35", (100, 80), pygame.Vector2(100, 80) + leaf, 30)
        pygame.draw.circle(canvas, "#3F8F35", pygame.Vector2(100, 80) + leaf, 18)
    pygame.draw.ellipse(canvas, "#D9EDB5", (58, 62, 84, 118))
    for side in (-1, 1):
        fist = (100 + side * 78, 104) if side == punch else (100 + side * 54, 132)
        pygame.draw.line(canvas, "#A9CF7A", (100 + side * 34, 122), fist, 14)
        pygame.draw.circle(canvas, "#6DB04F", fist, 21)
    draw_eyes(canvas, (84, 98, 15), (116, 98, 15), look=(punch, 0))

def draw_iceberg_lettuce(canvas):
    for x, y, radius in ((62, 132, 34), (138, 132, 34), (74, 98, 32), (126, 98, 32), (100, 84, 30)):
        pygame.draw.circle(canvas, "#8FD3E8", (x, y), radius)
    pygame.draw.circle(canvas, "#CFF2FA", (100, 132), 42)
    draw_eyes(canvas, (84, 128, 15), (116, 128, 15))

def draw_wallnut(canvas):
    pygame.draw.ellipse(canvas, "#A5652A", (44, 28, 112, 152))
    pygame.draw.ellipse(canvas, "#C08345", (60, 44, 44, 92))
    draw_eyes(canvas, (80, 88, 17), (120, 88, 17))

def draw_shovel(canvas):
    pygame.draw.line(canvas, "#8A5624", (150, 50), (90, 110), 16)
    pygame.draw.line(canvas, "#8A5624", (130, 30), (170, 70), 16)
    pygame.draw.polygon(canvas, "#6F7880", [(70, 85), (115, 130), (75, 170), (28, 172), (30, 125)])

def draw_mower(canvas):
    pygame.draw.line(canvas, "#7A828A", (70, 110), (22, 48), 12)
    pygame.draw.line(canvas, BLACK, (10, 48), (40, 48), 14)
    pygame.draw.rect(canvas, "#D8362A", (50, 88, 126, 50), border_radius=14)
    pygame.draw.rect(canvas, "#4A5056", (88, 62, 50, 32), border_radius=6)
    for x in (72, 152):
        pygame.draw.circle(canvas, "#2E2E2E", (x, 144), 24)
        pygame.draw.circle(canvas, "#C9CED3", (x, 144), 10)

# Used until a plant gets a model of its own
def draw_unknown_plant(canvas):
    draw_stem(canvas)
    pygame.draw.circle(canvas, "#B05CC8", (100, 78), 46)
    draw_eyes(canvas, (84, 74, 15), (116, 74, 15))

# Colours of the skin, suit and trousers of a zombie, depending on what happened to it
ZOMBIE_COLOURS = {
    "normal": ("#B9C4AE", "#6B4A35", "#3E4A66"),
    "frozen": ("#BFE6F5", "#6E9DB8", "#5A7FA6"),
    "chilled": ("#A9CBD6", "#5F6F80", "#465F85"),
    "poisoned": ("#B7A3D0", "#5C4A5E", "#4A3E66"),
    "charmed": ("#E3A6E8", "#8B4A9C", "#5E3A86")
}

# Zombies face left. The pose counts from 0 to POSES - 1 to animate the walking and chewing.
def draw_zombie(canvas, hat, pose, eating, look=None):
    skin, suit, trousers = ZOMBIE_COLOURS[look or "normal"]
    
    # Goes smoothly from 1 to -1 and back
    swing = math.cos(2 * math.pi * pose / POSES)
    stride = 16 if eating else round(24 * swing)
    for hip, foot in ((88, 100 - stride), (112, 100 + stride)):
        pygame.draw.line(canvas, trousers, (hip, 130), (foot, 182), 18)
    
    pygame.draw.rect(canvas, suit, (72, 84, 56, 62), border_radius=12)
    # The arms reach forward, and swing while eating
    pygame.draw.rect(canvas, skin, (34, 103 - round(7 * swing) if eating else 96, 62, 13), border_radius=6)
    pygame.draw.circle(canvas, skin, (98, 56), 33)
    draw_eyes(canvas, (80, 58, 13), (108, 58, 13), look=(-1, 0))
    
    if hat == "conehead":
        pygame.draw.polygon(canvas, "#F07A1A", [(66, 38), (130, 38), (98, 9)])
    elif hat == "buckethead":
        pygame.draw.polygon(canvas, "#87919A", [(64, 42), (132, 42), (122, 8), (74, 8)])

PLANT_MODELS = {
    "peashooter": draw_peashooter,
    "sunflower": draw_sunflower,
    "wallnut": draw_wallnut,
    "repeater": draw_repeater,
    "bloomerang": draw_bloomerang,
    "bonkchoy": draw_bonk_choy,
    "iceberglettuce": draw_iceberg_lettuce,
    "twinsunflower": draw_twin_sunflower,
    "kernelpult": draw_kernel_pult,
    "snapdragon": draw_snapdragon,
    "spikeweed": draw_spikeweed,
    "springbean": draw_spring_bean,
    "threepeater": draw_threepeater,
    "spikerock": draw_spikerock,
    "cherrybomb": draw_cherry_bomb,
    "coconutcannon": draw_coconut_cannon
}

# How high lobbed projectiles fly, in cells
LOB_HEIGHT = 0.9

# Puts a black copy of the shape behind it, shifted in every direction
def add_outline(canvas):
    shape = pygame.mask.from_surface(canvas).to_surface(setcolor=BLACK, unsetcolor=(0, 0, 0, 0))
    outlined = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    for angle in range(0, 360, 15):
        outlined.blit(shape, pygame.Vector2(MODEL_OUTLINE, 0).rotate(angle))
    outlined.blit(canvas, (0, 0))
    return outlined

# Each model is only drawn once per size, then reused
@lru_cache(maxsize=None)
def make_model(draw, size, *details):
    canvas = pygame.Surface((CANVAS, CANVAS), pygame.SRCALPHA)
    draw(canvas, *details)
    return pygame.transform.smoothscale(add_outline(canvas), (size, size))

def plant_model(name, size, *details):
    return make_model(PLANT_MODELS.get(name, draw_unknown_plant), size, *details)

@lru_cache(maxsize=None)
def get_font(size):
    return pygame.font.Font(None, size)

def draw_text(screen, text, size, colour, **position):
    label = get_font(size).render(text, True, colour)
    screen.blit(label, label.get_rect(**position))

def draw_box(screen, colour, box):
    pygame.draw.rect(screen, colour, box)
    pygame.draw.rect(screen, BLACK, box, BOX_OUTLINE)

def draw_health_bar(screen, centre_x, y, width, fraction):
    bar = pygame.Rect(0, 0, width, 7)
    bar.midtop = (centre_x, y)
    pygame.draw.rect(screen, BLACK, bar, border_radius=3)
    bar.width = max(round(width * fraction), 4)
    colour = "#5BD75B" if fraction > 0.5 else "#F2B134" if fraction > 0.25 else "#E5483B"
    pygame.draw.rect(screen, colour, bar.inflate(-2, -2), border_radius=3)

def draw_lawn(screen, rows, cols, size):
    pygame.draw.rect(screen, STRIP_COLOUR, (SIDEBAR_WIDTH, 0, MOWER_STRIP, rows * size))
    for r in range(rows):
        for c in range(cols):
            cell = pygame.Rect(LAWN_LEFT + c * size, r * size, size, size)
            
            # To select the colour
            if (r + c) % 2 == 0:
                pygame.draw.rect(screen, LAWN_ONE, cell)
            else:
                pygame.draw.rect(screen, LAWN_TWO, cell)

def speed_buttons(screen):
    width = (SIDEBAR_WIDTH - 16) // SPEEDS_PER_ROW
    buttons = {}
    for i, speed in enumerate(SPEEDS):
        row, col = divmod(i, SPEEDS_PER_ROW)
        buttons[speed] = pygame.Rect(8 + col * width, screen.get_height() - 64 + row * 30, width - 4, 26)
    return buttons

# Returns the speed whose button is at this position, or None
def speed_at(screen, position):
    for speed, button in speed_buttons(screen).items():
        if button.collidepoint(position):
            return speed
    return None

def shovel_button(screen):
    return pygame.Rect(8, screen.get_height() - 186, SIDEBAR_WIDTH - 16, 28)

# Switches between watching the AI and playing yourself
def player_button(screen):
    return pygame.Rect(8, screen.get_height() - 154, SIDEBAR_WIDTH - 16, 28)

def seed_packet(slot):
    return pygame.Rect(8, CARD_TOP + slot * (CARD_HEIGHT + CARD_GAP), SIDEBAR_WIDTH - 16, CARD_HEIGHT)

# Returns the number of the plant whose seed packet is at this position, or None
def seed_packet_at(game, position):
    for slot, plant_type in enumerate(game.chosen):
        if seed_packet(slot).collidepoint(position):
            return plant_type
    return None

# Returns the row whose lawn mower is at this position, or None
def mower_at(game, size, position):
    row = position[1] // size
    return row if SIDEBAR_WIDTH <= position[0] < LAWN_LEFT and 0 <= row < game.rows else None

# The cards to choose plants from before the level starts, as {plant number: box}
CHOICES_PER_ROW = 6

def choice_cards(screen, game):
    width, height, gap = 178, 104, 10
    left = LAWN_LEFT + (screen.get_width() - LAWN_LEFT - CHOICES_PER_ROW * (width + gap) + gap) // 2
    cards = {}
    for i in range(len(game.plant_types)):
        row, col = divmod(i, CHOICES_PER_ROW)
        cards[i] = pygame.Rect(left + col * (width + gap), 84 + row * (height + gap), width, height)
    return cards

def choice_at(screen, game, position):
    for plant_type, card in choice_cards(screen, game).items():
        if card.collidepoint(position):
            return plant_type
    return None

def start_button(screen):
    button = pygame.Rect(0, 0, 300, 56)
    button.midbottom = ((LAWN_LEFT + screen.get_width()) // 2, screen.get_height() - 14)
    return button

# Returns the (row, column) of the lawn at this position, or None
def cell_at(game, size, position):
    row, col = position[1] // size, (position[0] - LAWN_LEFT) // size
    if 0 <= row < game.rows and 0 <= col < game.cols:
        return row, col
    return None

def draw_seed_packets(screen, game, selected):
    for i in range(SEED_SLOTS):
        card = seed_packet(i)
        if i >= len(game.chosen):
            draw_box(screen, SLOT_COLOUR, card)
            continue

        plant_type = game.chosen[i]
        name, stats = game.plant_names[plant_type], game.plant_types[plant_type]
        draw_box(screen, CARD_COLOUR, card)
        screen.blit(plant_model(name, CARD_HEIGHT - 4), (card.x + 10, card.y + 2))
        draw_text(screen, str(stats["sun_cost"]), 30, TEXT_DARK, center=(card.right - 34, card.centery))
        
        # The shade shrinks as the seed recharges. Seeds that cost too much are lightly shaded.
        shade = pygame.Surface(card.size, pygame.SRCALPHA)
        if game.sun < stats["sun_cost"]:
            shade.fill((0, 0, 0, 90))
        left = game.recharge[plant_type] / max(to_ticks(stats["seed_recharge_time"]), 1)
        shade.fill((0, 0, 0, 160), (0, 0, card.width, round(card.height * left)))
        screen.blit(shade, card)
        if selected == plant_type:
            pygame.draw.rect(screen, SUN_COLOUR, card, 4)

def format_time(seconds):
    minutes, seconds = divmod(int(seconds), 60)
    return f"{minutes}:{seconds:02}"

def draw_sidebar(screen, game, controls, real_seconds):
    height = screen.get_height()
    pygame.draw.rect(screen, SIDEBAR_COLOUR, (0, 0, SIDEBAR_WIDTH, height))
    pygame.draw.rect(screen, BLACK, (SIDEBAR_WIDTH - BOX_OUTLINE, 0, BOX_OUTLINE, height))
    draw_sun_at(screen, SUN_COUNTER, 52)
    draw_text(screen, str(game.sun), 38, TEXT_LIGHT, midleft=(70, SUN_COUNTER[1]))
    draw_seed_packets(screen, game, controls.selected)

    if controls.playing:
        button = shovel_button(screen)
        draw_box(screen, CARD_COLOUR, button)
        shovel = make_model(draw_shovel, button.height)
        screen.blit(shovel, shovel.get_rect(center=button.center))
        if controls.selected == SHOVEL:
            pygame.draw.rect(screen, SUN_COLOUR, button, 4)

    button = player_button(screen)
    draw_box(screen, CARD_COLOUR, button)
    draw_text(screen, "Watch the AI" if controls.playing else "Play yourself", 26, TEXT_DARK, center=button.center)

    remaining = len(game.spawns) - game.next_spawn + len(game.zombies)
    lines = (("Game time", format_time(game.seconds)), ("Real time", format_time(real_seconds)), ("Zombies left", str(remaining)))
    for i, (label, value) in enumerate(lines):
        y = height - 113 + i * 18
        draw_text(screen, label, 22, TEXT_LIGHT, midleft=(10, y))
        draw_text(screen, value, 22, TEXT_LIGHT, midright=(SIDEBAR_WIDTH - 10, y))
    
    for choice, button in speed_buttons(screen).items():
        chosen = choice == controls.speed
        draw_box(screen, SUN_COLOUR if chosen else CARD_COLOUR, button)
        draw_text(screen, f"{choice}x", 18, TEXT_DARK, center=button.center)
        if not chosen:
            shade = pygame.Surface(button.size, pygame.SRCALPHA)
            shade.fill((0, 0, 0, 90))
            screen.blit(shade, button)

def draw_plants(screen, game, size):
    for plant in game.plants:
        x, y = LAWN_LEFT + plant.col * size, plant.row * size
        look = game.look(plant)
        details = (look,) if look else ()
        screen.blit(plant_model(game.plant_names[plant.type], size, *details), (x, y))
        
        fraction = plant.health / plant.max_health
        if fraction < 1:
            draw_health_bar(screen, x + size // 2, y + size - 10, size // 2, fraction)

# One big drawing that fades out
def show_blast(screen, box, size, strength):
    model = make_model(draw_blast, max(box.size)).copy()
    model.set_alpha(round(230 * strength))
    screen.blit(model, model.get_rect(center=box.center))

# The same drawing on every tile
def show_tiles(screen, box, size, strength, draw):
    model = make_model(draw, size).copy()
    model.set_alpha(round(100 + 110 * strength))
    for x in range(box.left, box.right, size):
        for y in range(box.top, box.bottom, size):
            screen.blit(model, (x, y))

def show_flames(screen, box, size, strength):
    show_tiles(screen, box, size, strength, draw_flames)

def show_gas(screen, box, size, strength):
    show_tiles(screen, box, size, strength, draw_gas)

# A straight light along the middle of the box
def show_beam(screen, box, size, strength):
    for colour, height in (("#E8452A", 0.2), ("#FFE9C9", 0.08)):
        thickness = max(round(size * height * strength), 1)
        pygame.draw.rect(screen, colour, (box.left, box.centery - thickness // 2 - size // 9, box.width, thickness))

# A ring that grows until it fills the box
def show_shockwave(screen, box, size, strength):
    ring = box.scale_by(1 - 0.7 * strength)
    pygame.draw.ellipse(screen, BLACK, ring, 9)
    pygame.draw.ellipse(screen, "#F7E7B0", ring.inflate(-4, -4), 5)

# Goes from one corner of the box to the other, with a few random bends
def show_lightning(screen, box, size, strength):
    start, end = pygame.Vector2(box.topleft), pygame.Vector2(box.left + box.width, box.top + box.height)
    bends = random.Random(round(strength * 10))
    points = [start.lerp(end, i / 5) + (0 if i in (0, 5) else bends.uniform(-0.12, 0.12) * size,) * 2 for i in range(6)]
    pygame.draw.lines(screen, "#3E7BD6", False, points, 7)
    pygame.draw.lines(screen, "#E8F6FF", False, points, 3)

# What Game.show can show. "strength" goes from 1 to 0 while it fades.
EFFECTS = {
    "blast": show_blast,
    "flames": show_flames,
    "gas": show_gas,
    "beam": show_beam,
    "shockwave": show_shockwave,
    "lightning": show_lightning
}

# Fire, explosions and other things that only last a moment, over the plants and zombies
def draw_effects(screen, game, size):
    # Big ones go over the edge of the lawn
    screen.set_clip((LAWN_LEFT, 0, game.cols * size, game.rows * size))
    for effect in game.effects:
        box = pygame.Rect(LAWN_LEFT + round(effect.x * size), round(effect.y * size), round(effect.width * size), round(effect.height * size))
        EFFECTS[effect.kind](screen, box, size, effect.ticks / effect.total)
    screen.set_clip(None)

# "progress" goes from 0 to 1 between the previous tick and the latest one. These two work out
# where something was at that moment, which gives the in-between frames.
def projectile_x(projectile, progress):
    return projectile.x - projectile.speed * TICK_SECONDS * (1 - progress)

def zombie_x(game, zombie, progress):
    if zombie.eating or zombie.frozen or zombie.stunned:
        return zombie.x
    speed = game.zombie_types[zombie.name]["speed"]
    if zombie.chilled or zombie.slowed:
        speed /= 2
    # The ones on our side walk to the right
    return zombie.x + (-speed if zombie.charmed else speed) * TICK_SECONDS * (1 - progress)

def zombie_look(zombie):
    if zombie.frozen:
        return "frozen"
    if zombie.charmed:
        return "charmed"
    if zombie.poisoned:
        return "poisoned"
    return "chilled" if zombie.chilled else None

# Whether a projectile is still inside the plant that shot it
def is_leaving(game, projectile, x):
    plant = game.grid[projectile.row][min(int(projectile.home), game.cols - 1)]
    return plant is not None and plant.type == projectile.type and abs(x - projectile.home) < 0.45

# Draws either the projectiles that are still leaving their own plant, or all the others
def draw_projectiles(screen, game, size, progress, leaving):
    for projectile in game.projectiles:
        x = projectile_x(projectile, progress)
        if is_leaving(game, projectile, x) != leaving:
            continue
        # Level with the peashooter's snout
        centre = (LAWN_LEFT + round(x * size), round((projectile.row + 0.39) * size))
        if game.plant_types[projectile.type]["lobbed"]:
            flown = min(max((x - projectile.home) / max(projectile.aim - projectile.home, 0.1), 0), 1)
            centre = (centre[0], centre[1] - round(LOB_HEIGHT * size * math.sin(math.pi * flown)))
            if projectile.butter:
                model = make_model(draw_butter, size // 3)
                screen.blit(model, model.get_rect(center=centre))
            else:
                pygame.draw.circle(screen, BLACK, centre, size // 14)
                pygame.draw.circle(screen, SUN_COLOUR, centre, size // 18)
            continue
        if game.plant_types[projectile.type]["max_targets"] > 1:
            # Spins as it flies
            model = pygame.transform.rotate(make_model(draw_boomerang, size // 3), -projectile.x * 240)
            screen.blit(model, model.get_rect(center=centre))
            continue
        if game.plant_types[projectile.type]["splash_damage"]:
            pygame.draw.circle(screen, BLACK, centre, size // 6)
            pygame.draw.circle(screen, "#B98A55", centre, size // 7)
            continue
        pygame.draw.circle(screen, BLACK, centre, size // 11)
        pygame.draw.circle(screen, PEA_GREEN, centre, size // 14)

def draw_zombies(screen, game, size, progress):
    seconds = game.seconds - (1 - progress) * TICK_SECONDS
    pose = int(seconds / CYCLE_SECONDS * POSES) % POSES
    for zombie in sorted(game.zombies + game.allies, key=lambda z: z.row):
        # Line the middle of the model up with the middle of the zombie's body
        centre_x = LAWN_LEFT + round((zombie_x(game, zombie, progress) + ZOMBIE_WIDTH / 2) * size)
        y = zombie.row * size
        still = zombie.frozen or zombie.stunned
        model = make_model(draw_zombie, size, zombie.name, 0 if still else pose, zombie.eating, zombie_look(zombie))
        if zombie.charmed:
            model = pygame.transform.flip(model, True, False)
        screen.blit(model, (centre_x - size // 2, y))
        if zombie.stunned and zombie.buttered:
            butter = make_model(draw_butter, size // 2)
            screen.blit(butter, butter.get_rect(center=(centre_x, y + size // 8)))
        elif zombie.stunned:
            # Stars that circle around its head
            for i in range(3):
                offset = pygame.Vector2(size * 0.24, 0).rotate(i * 120 + seconds * 200)
                star = make_model(draw_star, size // 6)
                screen.blit(star, star.get_rect(center=(centre_x + round(offset.x), y + size // 8 + round(offset.y / 3))))
        
        fraction = zombie.health / game.zombie_types[zombie.name]["max_health"]
        if fraction < 1:
            draw_health_bar(screen, centre_x, y + size - 8, size // 2, fraction)

def draw_mowers(screen, game, size, progress):
    model = make_model(draw_mower, round(MOWER_STRIP * 0.95))
    for mower in game.mowers:
        if mower is not None:
            x = mower.x - (MOWER_SPEED * TICK_SECONDS * (1 - progress) if mower.moving else 0)
            screen.blit(model, model.get_rect(center=(LAWN_LEFT + round((x + MOWER_WIDTH / 2) * size), round((mower.row + 0.6) * size))))

# Suns that are worth less than usual are smaller
def sun_size(amount, size):
    return size // 2 if amount >= NORMAL_SUN else size // 3

# A soft light around a sun, so that it stands out from the yellow of a Sunflower
@lru_cache(maxsize=None)
def sun_glow(size):
    glow = pygame.Surface((size, size), pygame.SRCALPHA)
    for i in range(12):
        pygame.draw.circle(glow, (255, 250, 200, 14 + i * 12), (size // 2, size // 2), round(size / 2 * (1 - i / 14)))
    return glow

def draw_sun_at(screen, centre, size, glow=False):
    centre = (round(centre[0]), round(centre[1]))
    if glow:
        light = sun_glow(round(size * 1.7))
        screen.blit(light, light.get_rect(center=centre))
    model = make_model(draw_sun, size)
    screen.blit(model, model.get_rect(center=centre))

# Moves a sun from where it appears, to where it lands, then to the counter.
# "left" is the seconds until the game adds this sun, and "hop" is how high it jumps on the way.
def draw_moving_sun(screen, start, landing, left, travel_time, hop, width, glow=False):
    start, landing = pygame.Vector2(start), pygame.Vector2(landing)
    if left < SUN_FLY:
        position = landing.lerp(SUN_COUNTER, 1 - left / SUN_FLY)
    else:
        progress = min(1 - (left - SUN_FLY - SUN_REST) / travel_time, 1)
        if progress < 0:
            return
        position = start.lerp(landing, progress)
        position.y -= hop * 4 * progress * (1 - progress)
    draw_sun_at(screen, position, width, glow)

# Returns the sun on the lawn at this position that can be picked up, or None
def sun_at(game, size, position):
    # The latest one is drawn on top
    for sun in reversed(game.suns):
        x, y = sun.position()
        if sun.flying is None and math.dist(position, (LAWN_LEFT + x * size, y * size)) <= SUN_REACH * size:
            return sun
    return None

# The suns a person has to pick up
def draw_lawn_suns(screen, game, size, progress):
    for sun in game.suns:
        x, y = sun.position(progress)
        position = pygame.Vector2(LAWN_LEFT + x * size, y * size)
        if sun.flying is not None:
            left = (sun.flying + 1 - progress) * TICK_SECONDS
            position = position.lerp(SUN_COUNTER, min(max(1 - left / SUN_FLY, 0), 1))
        draw_sun_at(screen, position, sun_size(sun.amount, size), glow=True)

# The suns that fall from the sky for the AI. The game already knows when the next one is due, so the animation is worked
# out from that, and ends when the game adds the sun to the counter.
def draw_suns(screen, game, size, progress):
    if not game.auto_collect:
        draw_lawn_suns(screen, game, size, progress)
        return

    # Time left in the current tick
    extra = (1 - progress) * TICK_SECONDS
    
    interval = to_ticks(game.level["sky_sun_interval"])
    # Subtracting 1 keeps the sun visible until the end of the tick that adds it
    drop, passed = divmod(max(game.ticks - 1, 0), interval)
    # The drop number picks the cell, so the sun keeps the same target while it falls
    cell = random.Random(drop)
    x = LAWN_LEFT + (cell.randrange(game.cols) + 0.5) * size
    y = (cell.randrange(game.rows) + 0.5) * size
    draw_moving_sun(screen, (x, -size / 2), (x, y), (interval - 1 - passed) * TICK_SECONDS + extra, SUN_FALL, 0, size // 2)

# The suns that plants made for the AI: a list of (plant, sun number, amount, when). This uses real time instead of game
# time, because at higher speeds they would be gone before anyone sees them.
def draw_popped_suns(screen, size, popped):
    now = pygame.time.get_ticks()
    for plant, i, amount, time in popped:
        left = SUN_POP + SUN_REST + SUN_FLY - (now - time) / 1000
        if left > 0:
            x, y = LAWN_LEFT + (plant.col + 0.5) * size, (plant.row + 0.4) * size
            landing = (x + (0.25 - i * 0.5) * size, y + 0.35 * size)
            draw_moving_sun(screen, (x, y), landing, left, SUN_POP, size * 0.6, sun_size(amount, size), glow=True)

# Shown before the level starts: the plants to choose from, and which zombies are coming
def draw_chooser(screen, game, playing):
    shade = pygame.Surface((screen.get_width() - LAWN_LEFT, screen.get_height()), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 140))
    screen.blit(shade, (LAWN_LEFT, 0))
    middle = (LAWN_LEFT + screen.get_width()) // 2
    title = "Choose your plants" if playing else "The AI is choosing its plants"
    draw_text(screen, f"{title} ({len(game.chosen)}/{game.slots})", 52, TEXT_LIGHT, center=(middle, 44))
    
    for plant_type, card in choice_cards(screen, game).items():
        stats = game.plant_types[plant_type]
        draw_box(screen, CARD_COLOUR, card)
        screen.blit(plant_model(game.plant_names[plant_type], 70), (card.x + 10, card.y + 4))
        draw_text(screen, str(stats["sun_cost"]), 36, TEXT_DARK, center=(card.right - 42, card.y + 40))
        draw_text(screen, stats["display_name"], 24, TEXT_DARK, center=(card.centerx, card.bottom - 16))
        if plant_type in game.chosen:
            pygame.draw.rect(screen, SUN_COLOUR, card, 6)
    
    draw_text(screen, "Zombies in this level", 30, TEXT_LIGHT, center=(middle, 442))
    counts = Counter(spawn["zombie"] for spawn in game.spawns)
    names = [name for name in game.zombie_types if counts[name]]
    for i, name in enumerate(names):
        x = middle + round((i - (len(names) - 1) / 2) * 170)
        model = make_model(draw_zombie, 100, name, 0, False, False)
        screen.blit(model, model.get_rect(center=(x - 24, 502)))
        draw_text(screen, f"x {counts[name]}", 34, TEXT_LIGHT, midleft=(x + 22, 502))
    
    if playing:
        button = start_button(screen)
        draw_box(screen, SUN_COLOUR if game.chosen else SLOT_COLOUR, button)
        draw_text(screen, "Start the level", 36, TEXT_DARK, center=button.center)

def draw_result(screen, game):
    shade = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 140))
    screen.blit(shade, (0, 0))
    text = "LEVEL COMPLETE!" if game.status == WON else "THE ZOMBIES GOT IN!"
    centre = pygame.Vector2(screen.get_rect().center)
    draw_text(screen, text, 100, TEXT_LIGHT, center=centre)
    draw_text(screen, "Click the lawn or press R to start again", 40, TEXT_LIGHT, center=centre + (0, 70))

# Outlines the cell under the mouse, with a faint preview of the plant if it can go there
def draw_selected(screen, game, size, selected):
    cell = cell_at(game, size, pygame.mouse.get_pos())
    if selected is None or cell is None:
        return

    row, col = cell
    corner = (LAWN_LEFT + col * size, row * size)
    if selected != SHOVEL and game.can_place(row, col, selected):
        preview = plant_model(game.plant_names[selected], size).copy()
        preview.set_alpha(130)
        screen.blit(preview, corner)
    pygame.draw.rect(screen, TEXT_LIGHT, (*corner, size, size), 3)

# "removed" maps each (row, column) to when the AI removed its plant. This uses real time instead
# of game time, so the border stays visible for just as long at higher speeds.
def draw_removed(screen, size, removed):
    now = pygame.time.get_ticks()
    for (row, col), time in removed.items():
        if now - time < REMOVED_MILLISECONDS:
            pygame.draw.rect(screen, REMOVED_COLOUR, (LAWN_LEFT + col * size, row * size, size, size), 5)

def human_renderer(screen, game, size, controls, removed, real_seconds, progress=1.0, popped=()):
    # The game stops moving once it is over
    if game.status != PLAYING:
        progress = 1.0
    
    draw_lawn(screen, game.rows, game.cols, size)
    # Peas start behind their own plant, so they appear to come out of the snout. Then they fly over other plants.
    draw_projectiles(screen, game, size, progress, leaving=True)
    draw_plants(screen, game, size)
    draw_projectiles(screen, game, size, progress, leaving=False)
    draw_mowers(screen, game, size, progress)
    draw_zombies(screen, game, size, progress)
    draw_effects(screen, game, size)
    draw_removed(screen, size, removed)
    draw_sidebar(screen, game, controls, real_seconds)
    if game.status == PLAYING:
        draw_selected(screen, game, size, controls.selected)
        draw_suns(screen, game, size, progress)
        draw_popped_suns(screen, size, popped)
    elif game.status == CHOOSING:
        draw_chooser(screen, game, controls.playing)
    else:
        draw_result(screen, game)
    
    pygame.display.flip()
