import math
import random
from collections import Counter
from functools import lru_cache
import pygame
from simulation.attributes import load_attributes
from simulation.challenges import CHALLENGES
from simulation.game import CHOOSING, PLANNING, PLAYING, SEED_SLOTS, WON
from simulation.pieces import FrozenZombie, GRAVE_HEALTH, ICE_HEALTH, MAX_PLANT_FOOD, MOWER_SPEED, MOWER_WIDTH, NORMAL_SUN, RISE_SECONDS, SUN_FALL, SUN_FLY, SUN_POP, TICK_SECONDS, WIND_SECONDS, ZOMBIE_WIDTH, to_ticks
from display.plant_models import GROUND_MODELS, PLANT_MODELS, SHOT_MODELS
from display.world_themes import theme_of
from display.element_models import ELEMENT_EFFECTS, ELEMENT_MODELS, TILE_MODELS
from display.zombie_models import BLOCK_MODELS, SPELL_MODELS, ZOMBIE_EFFECTS, ZOMBIE_MODELS
from display.zombie_models.shared import POSES, SKIN, Look, ordinary
from display.plant_models.shared import BLACK, PEA, SUN_COLOUR, draw_butter, draw_eyes, draw_unknown_plant

LAWN_ONE = pygame.Color("#8DB63A")
LAWN_TWO = pygame.Color("#6E9A2C")
SAND_COLOURS = "#D9BE84", "#CDB075"
WATER_COLOURS = "#3E9BCB", "#3590C0"
WAVE_COLOUR = pygame.Color("#CFEFFA")
# Lies over the lawn at night, below the plants and zombies. The last number is how dark it is, out of 255.
NIGHT_COLOUR = (22, 24, 78, 150)
# Lies over the lawn in levels with cold winds, and the heaps of snow on it
SNOW_COLOUR = (222, 238, 250, 150)
SNOW_HEAP = pygame.Color("#F4FAFF")
# How much of a plant's own colour gets lost at each stage of frost, out of 255. The last one is inside a block of ice.
FROST_COLOUR = (196, 230, 252)
FROST_STRENGTHS = 0, 70, 125, 85
SIDEBAR_COLOUR = pygame.Color("#5A3A1E")
CARD_COLOUR = pygame.Color("#E8D9A8")
TEXT_LIGHT = pygame.Color("#FFF6D6")
TEXT_DARK = pygame.Color("#33220F")
TEXT_FAINT = pygame.Color("#A08A62")

# The bar to the left of the lawn, from top to bottom:
# sun, seed packets, who is playing, shovel, button to switch player, time, speed buttons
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

# Above and below the cards to choose plants from: the title, and the bar with the upcoming zombies
TITLE_HEIGHT = 70
UPCOMING_HEIGHT = 112
CHOICE_GAP = 6
# Cards that are at least this wide have room for the name of the plant
NAME_WIDTH = 130

# Below the lawn, with the bar that shows how far the level is
PROGRESS_STRIP = 48
PROGRESS_WIDTH = 0.6        # As a share of the lawn
PROGRESS_THICKNESS = 16
PROGRESS_COLOUR = pygame.Color("#A8D63A")
FLAG_COLOUR = pygame.Color("#D8362A")
# How long a flag takes to go up when its wave comes, in seconds of game time
FLAG_SECONDS = 0.5

# The big messages about waves stay for this many seconds of real time, and fade out during the last part.
# From this speed on there are none, because they would follow each other too quickly to read.
MESSAGE_SECONDS = 2.5
MESSAGE_FADE = 0.4
MESSAGE_SPEED_LIMIT = 25

# Stands for the shovel when a person picks it up instead of a plant
SHOVEL = "shovel"
# The same for plant food
FOOD = "food"
# The same for a minecart
CART = "cart"
# For a plant that was clicked and still needs a target, such as Banana Launcher
AIM = "aim"
FOOD_COLOUR = pygame.Color("#5BD93A")
# How big one piece of it is in the counter, in pixels
FOOD_SIZE = 30

# Border around a cell where the AI just removed a plant
REMOVED_COLOUR = pygame.Color("#E5281E")
REMOVED_MILLISECONDS = 500

# Keys 1 to 8 pick these in order
SPEEDS = (1, 2, 3, 4, 10, 25, 50, 100)
SPEEDS_PER_ROW = 4

# One full walking or chewing movement takes this many seconds
CYCLE_SECONDS = 0.8

# How long a wave on the water takes to move back and forth, in seconds
WAVE_SECONDS = 3
# How long the water takes to come in or go out, in seconds of game time
TIDE_SECONDS = 1.5
# How deep zombies are in the water, in cells
WATER_DEPTH = 0.2

# How long a sun lies still before it is collected for the AI, in seconds
SUN_REST = 0.8
# How close to the middle of a sun the mouse has to be to pick it up, in cells
SUN_REACH = 0.35

# Models are drawn on a 200 x 200 canvas, then shrunk, which smooths their edges
CANVAS = 200

# Thickness of the black outline: on that canvas for models, and in pixels for boxes
MODEL_OUTLINE = 6
BOX_OUTLINE = 2

def draw_sun(canvas):
    centre = pygame.Vector2(100, 100)
    for i in range(8):
        tip = pygame.Vector2(94, 0).rotate(i * 45)
        side = pygame.Vector2(62, 0)
        pygame.draw.polygon(canvas, SUN_COLOUR, [centre + tip, centre + side.rotate(i * 45 - 16), centre + side.rotate(i * 45 + 16)])
    pygame.draw.circle(canvas, SUN_COLOUR, centre, 54)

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

def draw_gas(canvas, colour="#B9D65A", light="#DDEE9C"):
    for x, y, radius in ((56, 84, 44), (128, 66, 42), (150, 130, 42), (78, 138, 46), (104, 100, 40)):
        pygame.draw.circle(canvas, colour, (x, y), radius)
    for x, y, radius in ((60, 78, 20), (132, 70, 18), (100, 132, 22)):
        pygame.draw.circle(canvas, light, (x, y), radius)

def draw_fumes(canvas):
    draw_gas(canvas, "#A874D6", "#D9BDF0")

def draw_star(canvas):
    points = [pygame.Vector2(0, -90 if i % 2 == 0 else -40).rotate(i * 36) + (100, 100) for i in range(10)]
    pygame.draw.polygon(canvas, SUN_COLOUR, points)

# "cracks" goes from 0 for a whole grave to 3 for one that is about to fall apart
def draw_grave(canvas, cracks=0, gift=None):
    stone, light, dark = "#8D959C", "#A9B1B7", "#5C646B"
    pygame.draw.ellipse(canvas, "#6B4A2B", (22, 152, 156, 36))
    pygame.draw.rect(canvas, stone, (46, 22, 108, 148), border_top_left_radius=52, border_top_right_radius=52)
    pygame.draw.rect(canvas, light, (56, 32, 88, 130), 8, border_top_left_radius=44, border_top_right_radius=44)
    for y, width in ((74, 44), (94, 56), (114, 36)):
        pygame.draw.line(canvas, dark, (100 - width // 2, y), (100 + width // 2, y), 8)
    for points in ([(128, 26), (112, 52), (126, 72), (108, 98)], [(50, 124), (76, 114), (92, 136), (116, 128)],
                   [(152, 92), (130, 108), (142, 132), (122, 166)])[:cracks]:
        pygame.draw.lines(canvas, BLACK, False, points, 7)
    # What it leaves
    if gift:
        picture = pygame.Surface((CANVAS, CANVAS), pygame.SRCALPHA)
        (draw_sun if gift == "sun" else draw_food)(picture)
        canvas.blit(pygame.transform.smoothscale(picture, (84, 84)), (58, 48))
    # Broken corners
    if cracks > 1:
        pygame.draw.polygon(canvas, (0, 0, 0, 0), [(40, 16), (88, 16), (72, 40), (60, 44), (46, 74), (40, 74)])
    if cracks > 2:
        pygame.draw.polygon(canvas, (0, 0, 0, 0), [(126, 14), (162, 14), (162, 88), (146, 72), (142, 50)])

# Snow at the feet of a plant with frost on it, with more of it at the second stage
def draw_snowy_feet(canvas, stage):
    for x, y, radius in ((44, 178, 15), (70, 182, 13), (150, 180, 15)) + (((98, 180, 17), (124, 178, 19), (172, 176, 14), (24, 176, 14)) if stage > 1 else ()):
        pygame.draw.circle(canvas, SNOW_HEAP, (x, y), radius)

# The block of ice around a plant. It is clear, so that the plant and its eyes can be seen. "cracks" goes from 0 to 5.
def draw_ice(canvas, cracks):
    pygame.draw.polygon(canvas, (150, 208, 244, 105), [(26, 26), (156, 26), (176, 12), (46, 12)])
    pygame.draw.polygon(canvas, (112, 178, 228, 150), [(156, 26), (176, 12), (176, 168), (156, 188)])
    pygame.draw.rect(canvas, (166, 218, 248, 88), (26, 26, 130, 162))
    # Light on the front, and the edges
    for start, end, width in (((42, 74), (74, 42), 9), ((42, 100), (98, 44), 5), ((112, 176), (144, 144), 7)):
        pygame.draw.line(canvas, (255, 255, 255, 190), start, end, width)
    for points in ([(26, 26), (156, 26), (156, 188), (26, 188)], [(26, 26), (46, 12), (176, 12), (176, 168), (156, 188), (156, 26)]):
        pygame.draw.polygon(canvas, "#5E9CC8", points, 6)
    pygame.draw.line(canvas, "#5E9CC8", (156, 26), (176, 12), 6)
    for points in ([(156, 60), (134, 72), (140, 90), (122, 100)], [(26, 150), (50, 142), (56, 160), (78, 168)],
                   [(70, 26), (76, 48), (62, 58), (68, 74)], [(156, 128), (130, 134), (124, 152), (106, 156)],
                   [(26, 92), (46, 104), (40, 122), (62, 130)])[:cracks]:
        pygame.draw.lines(canvas, "#2F6A98", False, points, 9)
        pygame.draw.lines(canvas, "#F4FBFF", False, points, 4)

# A leaf in a bright green drop
def draw_food(canvas):
    pygame.draw.circle(canvas, FOOD_COLOUR, (100, 112), 74)
    pygame.draw.polygon(canvas, FOOD_COLOUR, [(44, 66), (100, 6), (156, 66)])
    pygame.draw.polygon(canvas, "#1E7A24", [(58, 138), (74, 78), (142, 62), (132, 128), (90, 152)])
    pygame.draw.line(canvas, "#B8F58A", (52, 158), (122, 86), 9)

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

# What each kind of zombie looks like. The ordinary ones are drawn in the clothes of their world.
def draw_zombie(canvas, name, look):
    if name in ZOMBIE_MODELS:
        ZOMBIE_MODELS[name].draw(canvas, look)
    else:
        ordinary(canvas, look, name)

def draw_zombie_head(canvas):
    pygame.draw.circle(canvas, SKIN, (100, 100), 84)
    draw_eyes(canvas, (58, 104, 33), (128, 104, 33), look=(-1, 0))

# How big the canvas of a zombie is, in cells
def zombie_size(name):
    return getattr(ZOMBIE_MODELS.get(name), "SIZE", 1)

# How big a zombie is after it was shrunk, compared to normal
SHRUNK = 0.62

# How big a Hot Potato is on top of a block of ice, compared to other plants
POTATO_SIZE = 0.42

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

# The same with frost on it, in three stages. The last one is for inside the ice.
@lru_cache(maxsize=None)
def frosty_plant_model(name, size, stage, *details):
    model = plant_model(name, size, *details).copy()
    shape = pygame.mask.from_surface(model)
    model.blit(shape.to_surface(setcolor=(*FROST_COLOUR, FROST_STRENGTHS[stage]), unsetcolor=(0, 0, 0, 0)), (0, 0))
    if stage < 3:
        # Snow lies on everything that has nothing above it, right below the black outline
        edge = round(size * MODEL_OUTLINE / CANVAS)
        snow = pygame.mask.Mask((size, size))
        snow.draw(shape, (0, edge))
        snow.erase(shape, (0, edge + round(size * 0.05 * stage)))
        model.blit(snow.overlap_mask(shape, (0, 0)).to_surface(setcolor=SNOW_HEAP, unsetcolor=(0, 0, 0, 0)), (0, 0))
        model.blit(make_model(draw_snowy_feet, size, stage), (0, 0))
    return model

# The same with a metal shell over it, which plant food gives to some plants
@lru_cache(maxsize=None)
def armored_plant_model(name, size, *details):
    model = plant_model(name, size, *details).copy()
    shape, edge = pygame.mask.from_surface(model), round(size * MODEL_OUTLINE / CANVAS)
    model.blit(shape.to_surface(setcolor=(150, 162, 178, 120), unsetcolor=(0, 0, 0, 0)), (0, 0))
    # A light on the left edge, and bolts
    light = pygame.mask.Mask((size, size))
    light.draw(shape, (edge, edge))
    light.erase(shape, (edge + size // 25, edge + size // 25))
    model.blit(light.overlap_mask(shape, (0, 0)).to_surface(setcolor="#F2F6FA", unsetcolor=(0, 0, 0, 0)), (0, 0))
    return model

# Drawn without the black outline of other models, which would cover what is inside
@lru_cache(maxsize=None)
def ice_model(size, cracks):
    canvas = pygame.Surface((CANVAS, CANVAS), pygame.SRCALPHA)
    draw_ice(canvas, cracks)
    return pygame.transform.smoothscale(canvas, (size, size))

@lru_cache(maxsize=None)
def get_font(size):
    return pygame.font.Font(None, size)

def draw_text(screen, text, size, colour, **position):
    label = get_font(size).render(text, True, colour)
    screen.blit(label, label.get_rect(**position))

# The big red letters of a message, with a black edge to read them over anything
@lru_cache(maxsize=None)
def message_label(text, edge=4):
    letters, shape = (get_font(78).render(text, True, colour) for colour in (FLAG_COLOUR, BLACK))
    label = pygame.Surface((letters.get_width() + 2 * edge, letters.get_height() + 2 * edge), pygame.SRCALPHA)
    for angle in range(0, 360, 30):
        label.blit(shape, pygame.Vector2(edge, edge) + pygame.Vector2(edge, 0).rotate(angle))
    label.blit(letters, (edge, edge))
    return label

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

# The empty lawn of a world, with the strip for the lawn mowers. It is only made once per size.
@lru_cache(maxsize=None)
def lawn_layer(rows, cols, size, world):
    theme, lawn = theme_of(world), pygame.Surface((MOWER_STRIP + cols * size, rows * size))
    tiles, strip = getattr(theme, "TILES", (LAWN_ONE, LAWN_TWO)), pygame.Rect(0, 0, MOWER_STRIP, rows * size)
    pygame.draw.rect(lawn, getattr(theme, "STRIP", STRIP_COLOUR), strip)
    if hasattr(theme, "decorate_strip"):
        theme.decorate_strip(lawn, strip)
    for row in range(rows):
        for col in range(cols):
            tile = pygame.Rect(MOWER_STRIP + col * size, row * size, size, size)
            pygame.draw.rect(lawn, tiles[(row + col) % 2], tile)
            if hasattr(theme, "decorate"):
                # Nothing can go over the edge of its tile
                lawn.set_clip(tile)
                theme.decorate(lawn, tile, row, col, random.Random(row * cols + col))
                lawn.set_clip(None)
    return lawn

def draw_lawn(screen, rows, cols, size, world=None):
    screen.blit(lawn_layer(rows, cols, size, world), (SIDEBAR_WIDTH, 0))

# How far the water has come, in columns from the right. Water that comes in reaches its place at the time of the wave,
# which is when plants are lost, and water that goes out leaves after it.
def shoreline(game, progress):
    if not game.tide_line:
        return 0
    now, tides = game.seconds - (1 - progress) * TICK_SECONDS, game.level["water"]["tides"]
    shore = tides[0]
    for wave, before, after in zip(game.waves[1:], tides, tides[1:]):
        start = wave["time"] - (TIDE_SECONDS if after > before else 0)
        if now > start:
            shore = before + (after - before) * min((now - start) / TIDE_SECONDS, 1)
    return shore

# One tile of water with two small waves, which move with the pose. The sand below shines through a bit.
@lru_cache(maxsize=None)
def water_tile(size, colour, pose):
    tile = pygame.Surface((size, size), pygame.SRCALPHA)
    tile.fill((*pygame.Color(colour)[:3], 225))
    for x, y in ((0.12, 0.3), (0.5, 0.74)):
        x += 0.06 * math.sin(2 * math.pi * (pose / POSES + y))
        for i in range(2):
            pygame.draw.arc(tile, WAVE_COLOUR, ((x + i * 0.16) * size, y * size, 0.18 * size, 0.12 * size), math.pi, 2 * math.pi, max(size // 45, 1))
    return tile

# The wet sand that the tide can reach, and the water where it is now
def draw_water(screen, game, size, progress):
    if not game.tide_line:
        return
    for row in range(game.rows):
        for col in range(game.cols - game.tide_line, game.cols):
            pygame.draw.rect(screen, SAND_COLOURS[(row + col) % 2], (LAWN_LEFT + col * size, row * size, size, size))
    
    pose = int((game.seconds - (1 - progress) * TICK_SECONDS) / WAVE_SECONDS * POSES) % POSES
    shore = LAWN_LEFT + round((game.cols - shoreline(game, progress)) * size)
    edge = LAWN_LEFT + game.cols * size
    for row in range(game.rows):
        # From the right edge, up to the tile that is only partly under water
        for left in range(edge - size, shore - size, -size):
            col = (left - LAWN_LEFT) // size
            tile = water_tile(size, WATER_COLOURS[(row + col) % 2], pose)
            hidden = max(shore - left, 0)
            screen.blit(tile, (left + hidden, row * size), (hidden, 0, size, size))
    pygame.draw.rect(screen, WAVE_COLOUR, (shore, 0, max(size // 20, 1), game.rows * size))

def window_size(rows, cols, size):
    return LAWN_LEFT + cols * size, rows * size + PROGRESS_STRIP

# In a Last Stand, this is over the progress bar until the zombies come
def zombies_button(game, size):
    return progress_bar(game, size).inflate(-400, 20)

def progress_bar(game, size):
    bar = pygame.Rect(0, 0, round(game.cols * size * PROGRESS_WIDTH), PROGRESS_THICKNESS)
    bar.center = (LAWN_LEFT + game.cols * size // 2, game.rows * size + 28)
    return bar

# The names of the plants, by number
PLANT_NAMES = list(load_attributes("plants"))
# The names of the worlds, and of the music in Neon Mixtape Tour
WORLD_NAMES = {name: stats["display_name"] for name, stats in load_attributes("worlds").items()}
MUSIC_NAMES = {"punk": "Punk", "pop": "Pop", "rap": "Rap", "eight_bit": "8-bit", "metal": "Metal"}

# Fills from right to left, the way the zombies walk. The notches are waves, and the flags are the waves that have one.
def draw_progress(screen, game, size):
    top = game.rows * size
    pygame.draw.rect(screen, SIDEBAR_COLOUR, (SIDEBAR_WIDTH, top, screen.get_width() - SIDEBAR_WIDTH, PROGRESS_STRIP))
    pygame.draw.rect(screen, BLACK, (SIDEBAR_WIDTH, top, screen.get_width() - SIDEBAR_WIDTH, BOX_OUTLINE))
    # The level hasn't started yet, and this is where the button to start it is
    if game.status == CHOOSING:
        return
    
    bar = progress_bar(game, size)
    # What special levels count goes below the name of the world
    status = ", ".join(ELEMENT_MODELS[name].status(game) for name in CHALLENGES if name in game.level and hasattr(ELEMENT_MODELS[name], "status"))
    draw_text(screen, WORLD_NAMES.get(game.world, ""), 26, TEXT_LIGHT, midleft=(LAWN_LEFT + 10, bar.centery - (10 if status else 0)))
    letters = next((number for number in range(24, 12, -1) if get_font(number).size(status)[0] < bar.left - LAWN_LEFT - 34), 12)
    draw_text(screen, status, letters, SUN_COLOUR, midleft=(LAWN_LEFT + 10, bar.centery + 11))
    if game.jam:
        draw_text(screen, f"Music: {MUSIC_NAMES[game.jam]}", 26, TEXT_LIGHT, midright=(screen.get_width() - 16, bar.centery))
    draw_box(screen, SLOT_COLOUR, bar.inflate(2 * BOX_OUTLINE, 2 * BOX_OUTLINE))
    front = bar.right - round(bar.width * game.progress)
    pygame.draw.rect(screen, PROGRESS_COLOUR, (front, bar.top, bar.right - front, bar.height))
    places = [bar.right - round(bar.width * (i + 1) / len(game.waves)) for i in range(len(game.waves))]
    for x in places[:-1]:
        pygame.draw.line(screen, BLACK, (x, bar.bottom - 5), (x, bar.bottom - 1))
    
    for wave, x in zip(game.waves, places):
        if wave["flag"]:
            raised = min(max((game.seconds - wave["time"]) / FLAG_SECONDS, 0), 1)
            y = bar.top - 4 - round(12 * raised)
            pygame.draw.line(screen, BLACK, (x, y - 1), (x, bar.bottom), 3)
            cloth = [(x + 1, y), (x + 23, y + 7), (x + 1, y + 14)]
            pygame.draw.polygon(screen, FLAG_COLOUR, cloth)
            pygame.draw.polygon(screen, BLACK, cloth, 2)
    box = food_box(game, size)
    for i in range(MAX_PLANT_FOOD):
        piece = make_model(draw_food, FOOD_SIZE - 4).copy()
        piece.set_alpha(255 if i < game.plant_food else 55)
        screen.blit(piece, (box.left + i * FOOD_SIZE + 2, box.top + 2))
    head = make_model(draw_zombie_head, 34)
    screen.blit(head, head.get_rect(center=(front, bar.centery)))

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

# What the seed slots hold: the plants that were brought along, or the ones on the conveyor belt
def shown_seeds(game):
    return game.chosen if game.belt is None else game.belt

# Returns the number of the plant whose seed packet is at this position, or None
def seed_packet_at(game, position):
    for slot, plant_type in enumerate(shown_seeds(game)):
        if seed_packet(slot).collidepoint(position):
            return plant_type
    return None

# Where the plant food is counted, on the right of the progress bar
def food_box(game, size):
    bar = progress_bar(game, size)
    return pygame.Rect(bar.right + 14, bar.centery - FOOD_SIZE // 2, FOOD_SIZE * MAX_PLANT_FOOD, FOOD_SIZE)

# Returns the row whose lawn mower is at this position, or None
def mower_at(game, size, position):
    row = position[1] // size
    return row if SIDEBAR_WIDTH <= position[0] < LAWN_LEFT and 0 <= row < game.rows else None

# Room for the text under the picture on a card of this width: the sun cost, and the name if it fits
def choice_text_height(width):
    return 44 if width >= NAME_WIDTH else 20

# The cards to choose plants from before the level starts, as {plant number: box}.
# The more plants there are, the smaller the cards, so all of them always fit without scrolling.
def choice_cards(screen, game):
    plants = [plant for plant in range(len(game.plant_types)) if game.allows(plant)]
    count = len(plants)
    area = pygame.Rect(LAWN_LEFT + 8, TITLE_HEIGHT, screen.get_width() - LAWN_LEFT - 16, screen.get_height() - TITLE_HEIGHT - UPCOMING_HEIGHT - 8)
    
    # How large the cards can be with this many in a row. They are never taller than the picture and the text need.
    def card_size(per_row):
        width = area.width // per_row - CHOICE_GAP
        height = area.height // math.ceil(count / per_row) - CHOICE_GAP
        return width, min(height, width + choice_text_height(width))
    
    # 3 rows of 8 cards have room for the names. With more plants, the tallest cards are best: they have the largest pictures.
    per_row = 8 if count <= 24 else max(range(9, count + 1), key=lambda number: card_size(number)[1])
    width, height = card_size(per_row)
    grid = pygame.Rect(0, 0, per_row * (width + CHOICE_GAP) - CHOICE_GAP, math.ceil(count / per_row) * (height + CHOICE_GAP) - CHOICE_GAP)
    grid.center = area.center
    cards = {}
    for i, plant in enumerate(plants):
        row, col = divmod(i, per_row)
        cards[plant] = pygame.Rect(grid.x + col * (width + CHOICE_GAP), grid.y + row * (height + CHOICE_GAP), width, height)
    return cards

def choice_at(screen, game, position):
    for plant_type, card in choice_cards(screen, game).items():
        if card.collidepoint(position):
            return plant_type
    return None

def start_button(screen):
    button = pygame.Rect(0, 0, 240, 64)
    button.midright = (screen.get_width() - 24, screen.get_height() - UPCOMING_HEIGHT // 2)
    return button

# Returns the (row, column) of the lawn at this position, or None
def cell_at(game, size, position):
    row, col = position[1] // size, (position[0] - LAWN_LEFT) // size
    if 0 <= row < game.rows and 0 <= col < game.cols:
        return row, col
    return None

def draw_seed_packets(screen, game, selected):
    seeds = shown_seeds(game)
    if game.belt is not None:
        draw_belt(screen, game)
    for i in range(SEED_SLOTS):
        card = seed_packet(i)
        if i >= len(seeds):
            if game.belt is None:
                draw_box(screen, SLOT_COLOUR, card)
            continue

        plant_type = seeds[i]
        name, stats = game.plant_names[plant_type], game.plant_types[plant_type]
        draw_box(screen, CARD_COLOUR, card)
        screen.blit(plant_model(name, CARD_HEIGHT - 4), (card.x + 10, card.y + 2))
        if game.belt is not None:
            # Nothing costs sun or recharges
            if selected == plant_type and seeds.index(plant_type) == i:
                pygame.draw.rect(screen, SUN_COLOUR, card, 4)
            continue
        draw_text(screen, str(game.cost(plant_type)), 30, TEXT_DARK, center=(card.right - 34, card.centery))
        
        # The shade shrinks as the seed recharges. Seeds that cost too much are lightly shaded.
        shade = pygame.Surface(card.size, pygame.SRCALPHA)
        if game.sun < game.cost(plant_type):
            shade.fill((0, 0, 0, 90))
        left = game.recharge[plant_type] / max(to_ticks(stats["seed_recharge_time"]), 1)
        shade.fill((0, 0, 0, 160), (0, 0, card.width, round(card.height * left)))
        screen.blit(shade, card)
        if selected == plant_type:
            pygame.draw.rect(screen, SUN_COLOUR, card, 4)

# The conveyor belt behind the seed packets. Its ribs move while the game does.
def draw_belt(screen, game):
    belt = seed_packet(0).union(seed_packet(SEED_SLOTS - 1))
    draw_box(screen, SLOT_COLOUR, belt)
    for y in range(belt.top + 18 - int(game.seconds * 12) % 18, belt.bottom - 2, 18):
        if y > belt.top + 2:
            pygame.draw.line(screen, "#5E5148", (belt.left + 4, y), (belt.right - 5, y), 3)

def format_time(seconds):
    minutes, seconds = divmod(int(seconds), 60)
    return f"{minutes}:{seconds:02}"

# Between the seed packets and the shovel
def player_label(screen):
    top = seed_packet(SEED_SLOTS - 1).bottom + 4
    return pygame.Rect(8, top, SIDEBAR_WIDTH - 16, shovel_button(screen).top - 4 - top)

# Who is playing, such as "run_003 (79% wins)". Long names get smaller letters.
def draw_player(screen, name):
    box = player_label(screen)
    draw_text(screen, "Playing now", 20, CARD_COLOUR, midtop=(box.centerx, box.top + 6))
    size = next((size for size in range(28, 12, -1) if get_font(size).size(name)[0] <= box.width), 12)
    screen.set_clip(box)
    draw_text(screen, name, size, TEXT_LIGHT, center=(box.centerx, box.bottom - 16))
    screen.set_clip(None)

def draw_sidebar(screen, game, controls, real_seconds, player_name):
    height = screen.get_height()
    pygame.draw.rect(screen, SIDEBAR_COLOUR, (0, 0, SIDEBAR_WIDTH, height))
    pygame.draw.rect(screen, BLACK, (SIDEBAR_WIDTH - BOX_OUTLINE, 0, BOX_OUTLINE, height))
    draw_sun_at(screen, SUN_COUNTER, 52)
    draw_text(screen, str(game.sun), 38, TEXT_LIGHT, midleft=(70, SUN_COUNTER[1]))
    draw_seed_packets(screen, game, controls.selected)
    draw_player(screen, player_name)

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

    remaining = len(game.spawns) - game.next_spawn + sum(not game.zombie_types[zombie.name]["thing"] for zombie in game.zombies)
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

# What lies on the tiles. A fallen plant is a faint grey copy of it.
# A special tile covers the whole tile. It is only made once per size.
@lru_cache(maxsize=None)
def tile_model(kind, size):
    canvas = pygame.Surface((CANVAS, CANVAS), pygame.SRCALPHA)
    TILE_MODELS[kind](canvas)
    return pygame.transform.smoothscale(canvas, (size, size))

def draw_tiles(screen, game, size):
    for (row, col), tile in game.tiles.items():
        if tile.kind in TILE_MODELS:
            screen.blit(tile_model(tile.kind, size), (LAWN_LEFT + col * size, row * size))

# What the elements of this level draw themselves, either below ("draw") or over ("draw_over") the zombies
def draw_elements(screen, game, size, progress, layer):
    for name, model in ELEMENT_MODELS.items():
        if name in game.level and hasattr(model, layer):
            getattr(model, layer)(screen, game, size, progress, LAWN_LEFT)

def draw_ground(screen, game, size):
    for patch in game.ground.values():
        name, corner = game.plant_names[patch.type], (LAWN_LEFT + patch.col * size, patch.row * size)
        if patch.kind == "fallen":
            if game.grid[patch.row][patch.col] is None:
                model = pygame.transform.grayscale(plant_model(name, size))
                model.set_alpha(110)
                screen.blit(model, corner)
        elif patch.kind == "scorched":
            for x, y, radius in ((0.5, 0.55, 0.3), (0.3, 0.42, 0.14), (0.72, 0.68, 0.16)):
                pygame.draw.circle(screen, "#3A2A20", (corner[0] + x * size, corner[1] + y * size), radius * size)
        elif name in GROUND_MODELS:
            screen.blit(make_model(GROUND_MODELS[name], size), corner)

# Draws something that comes out of the ground. "risen" goes from 0 to 1, and the rest of it is still hidden.
def draw_rising(screen, model, corner, risen):
    if risen >= 1:
        screen.blit(model, corner)
        return
    # Where the ground is in the drawings of zombies and graves
    ground = round(model.get_height() * 0.93)
    hidden = round(ground * (1 - max(risen, 0)))
    screen.blit(model, (corner[0], corner[1] + hidden), (0, 0, model.get_width(), ground - hidden))

def draw_graves(screen, game, size, progress):
    for grave in game.graves.values():
        if isinstance(grave, FrozenZombie):
            corner = LAWN_LEFT + grave.col * size, grave.row * size
            screen.blit(make_model(draw_zombie, size, grave.zombie, Look(0, False, "frozen", 0, game.world, 0)), corner)
            screen.blit(ice_model(size, min(int((1 - grave.health / ICE_HEALTH) * 6), 5)), corner)
            continue
        cracks = min(int((1 - grave.health / GRAVE_HEALTH) * 4), 3)
        risen = 1 if grave.born is None else (game.ticks - grave.born + progress) * TICK_SECONDS / RISE_SECONDS
        x, y, model = LAWN_LEFT + grave.col * size, grave.row * size, make_model(draw_grave, size, cracks, grave.gift)
        eater = game.grid[grave.row][grave.col]
        if eater is None:
            draw_rising(screen, model, (x, y), risen)
        else:
            # Only a Grave Buster can stand on it, which eats it from the top down
            gone = round(size * (0.1 + 0.16 * game.look(eater)))
            screen.blit(model, (x, y + gone), (0, gone, size, size - gone))

# A Hot Potato, which is small enough to leave the face of the plant below it visible
def draw_on_ice(screen, game, size, row, col):
    potato = game.tops[row][col]
    if potato is not None:
        x, y, width = LAWN_LEFT + col * size, row * size, round(size * POTATO_SIZE)
        light = warm_glow(size)
        screen.blit(light, light.get_rect(center=(x + size // 2, y + width // 2)))
        screen.blit(plant_model(game.plant_names[potato.type], width), (x + (size - width) // 2, y - size // 20))
        if potato.health < potato.max_health:
            draw_health_bar(screen, x + size // 2, y + width, width, potato.health / potato.max_health)

# A green light behind plants with plant food and zombies that carry it
@lru_cache(maxsize=None)
def food_glow(size):
    glow = pygame.Surface((size, size), pygame.SRCALPHA)
    for i in range(14):
        pygame.draw.circle(glow, (90, 240, 60, 14 + i * 9), (size // 2, size // 2), round(size / 2 * (1 - i / 18)))
    return glow

def draw_plants(screen, game, size):
    # Lily Pads lie below the plants that stand on them
    for plant in game.lily_pads + game.plants:
        x, y = LAWN_LEFT + plant.col * size, plant.row * size
        look = game.look(plant)
        details = (look,) if look else ()
        name = game.plant_names[plant.type]
        ice = game.ice.get((plant.row, plant.col))
        if plant.fed or plant.boosted:
            screen.blit(food_glow(size), (x, y))
        if ice is not None:
            if ice.kind == "ice":
                screen.blit(frosty_plant_model(name, size, 3, *details), (x, y))
                # One more crack after every 100 damage
                screen.blit(ice_model(size, min(int((1 - ice.health / ICE_HEALTH) * 6), 5)), (x, y))
                draw_on_ice(screen, game, size, plant.row, plant.col)
            else:
                screen.blit(plant_model(name, size, *details), (x, y))
                if ice.kind in BLOCK_MODELS:
                    screen.blit(make_model(BLOCK_MODELS[ice.kind], size, min(int((1 - ice.health / type(ice).health) * 6), 5)), (x, y))
        elif plant.enchanted and "enchanted" in SPELL_MODELS:
            screen.blit(make_model(SPELL_MODELS["enchanted"], size), (x, y))
        elif plant.armor:
            screen.blit(armored_plant_model(name, size, *details), (x, y))
        elif plant.frost:
            screen.blit(frosty_plant_model(name, size, plant.frost, *details), (x, y))
        else:
            screen.blit(plant_model(name, size, *details), (x, y))
        if plant.lulled and "lulled" in SPELL_MODELS:
            screen.blit(make_model(SPELL_MODELS["lulled"], size // 2), (x + size // 2, y))
        if game.is_swimming(plant):
            pygame.draw.arc(screen, WAVE_COLOUR, (x + size * 0.14, y + size * 0.82, size * 0.72, size * 0.14), math.pi, 2 * math.pi, max(size // 40, 1))
        
        fraction = plant.health / plant.max_health
        if fraction < 1:
            draw_health_bar(screen, x + size // 2, y + size - 10, size // 2, fraction)
        if plant.armor:
            draw_health_bar(screen, x + size // 2, y + size - 20, size // 2, plant.armor / game.plant_types[plant.type]["plant_food"]["armor"])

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

def show_fumes(screen, box, size, strength):
    show_tiles(screen, box, size, strength, draw_fumes)

# A straight light along the middle of the box
def show_beam(screen, box, size, strength):
    for colour, height in (("#E8452A", 0.2), ("#FFE9C9", 0.08)):
        thickness = max(round(size * height * strength), 1)
        pygame.draw.rect(screen, colour, (box.left, box.centery - thickness // 2 - size // 9, box.width, thickness))

# Like a beam, in the colours of the rainbow
def show_rainbow(screen, box, size, strength):
    thick = max(round(size * 0.07), 1)
    for i, colour in enumerate(("#F0503C", "#F6A93B", "#F2E14B", "#5BD75B", "#4F9BEE", "#A45BE0")):
        pygame.draw.rect(screen, colour, (box.left, box.centery - size // 5 + (i - 3) * thick, box.width, thick))

# A ring that grows until it fills the box
def show_shockwave(screen, box, size, strength):
    ring = box.scale_by(1 - 0.7 * strength)
    pygame.draw.ellipse(screen, BLACK, ring, 9)
    pygame.draw.ellipse(screen, "#F7E7B0", ring.inflate(-4, -4), 5)

# A curved stroke, for plants that hit what is in front of them
def show_swipe(screen, box, size, strength):
    for colour, thickness in ((BLACK, 13), ("#C9A8E8", 7)):
        pygame.draw.arc(screen, colour, box.inflate(-size // 5, -size // 5), -1.3, 1.3 - 1.6 * strength, thickness)

# Goes from one corner of the box to the other, with a few random bends
def show_lightning(screen, box, size, strength):
    start, end = pygame.Vector2(box.topleft), pygame.Vector2(box.left + box.width, box.top + box.height)
    bends = random.Random(round(strength * 10))
    points = [start.lerp(end, i / 5) + (0 if i in (0, 5) else bends.uniform(-0.12, 0.12) * size,) * 2 for i in range(6)]
    pygame.draw.lines(screen, "#3E7BD6", False, points, 7)
    pygame.draw.lines(screen, "#E8F6FF", False, points, 3)

# A blue ring that grows, and blue sparks around a machine that it switched off
def show_pulse(screen, box, size, strength):
    ring = box.scale_by(1 - 0.8 * strength)
    pygame.draw.ellipse(screen, "#3E7BD6", ring, 10)
    pygame.draw.ellipse(screen, "#A9ECFF", ring.inflate(-5, -5), 4)

def show_sparks(screen, box, size, strength):
    for i in range(4):
        spot = pygame.Vector2(box.center) + pygame.Vector2(size * 0.34, 0).rotate(i * 90 + strength * 200)
        pygame.draw.lines(screen, "#A9ECFF", False, [spot + (-size * 0.08, -size * 0.06), spot + (size * 0.02, 0), spot + (-size * 0.02, size * 0.03), spot + (size * 0.08, size * 0.08)], 4)

# White lines with a curl at the end that race to the right
def show_wind(screen, box, size, strength):
    for i in range(box.width // size):
        x = box.left + (i * 0.62 + (1 - strength) * 2) % 1 * box.width
        y = box.top + (0.3 + i % 3 * 0.24) * box.height
        curl = [pygame.Vector2(x, y - size * 0.1) + pygame.Vector2(0, size * (0.1 - turn * 0.015)).rotate(-turn * 60) for turn in range(6)]
        pygame.draw.lines(screen, "#E4F6EE", False, [(x - size * 0.8, y), *curl], 4)

# Snow that races to the left over a row. "done" is how much of it has passed, and "flakes" how thick it is.
def draw_snowstorm(screen, box, size, done, flakes):
    chance = random.Random(box.top)
    for i in range(flakes):
        x, y, radius, speed = chance.random(), chance.random(), chance.uniform(0.02, 0.05), chance.uniform(0.8, 1.6)
        place = pygame.Vector2(box.right - (x + done * speed) % 1 * box.width, box.top + y * box.height)
        pygame.draw.line(screen, "#A9D8F2", place, place + (size * 0.16, 0), max(size // 60, 1))
        pygame.draw.circle(screen, SNOW_HEAP, place, max(size * radius, 1))

# A cold wind: long white lines with a curl at the end, and snow
def show_cold_wind(screen, box, size, strength):
    done = 1 - strength
    draw_snowstorm(screen, box, size, done, 24)
    for i in range(6):
        x = box.right - ((i * 0.37 + box.top / 700) % 1 + done * 1.5) % 1 * box.width
        y = box.top + (0.2 + i % 3 * 0.28) * box.height
        curl = [pygame.Vector2(x, y - size * 0.1) + pygame.Vector2(0, size * (0.1 - turn * 0.015)).rotate(turn * 60) for turn in range(6)]
        points = [(x + size * 1.3, y), *curl]
        pygame.draw.lines(screen, "#7FB9DD", False, points, max(size // 20, 2))
        pygame.draw.lines(screen, "#FFFFFF", False, points, max(size // 40, 1))

# The first snow blows over a row shortly before a cold wind hits it
def draw_wind_warning(screen, game, size, progress):
    if not game.windy_rows:
        return
    screen.set_clip((LAWN_LEFT, 0, game.cols * size, game.rows * size))
    seconds = game.seconds - (1 - progress) * TICK_SECONDS
    for row in game.windy_rows:
        box = pygame.Rect(LAWN_LEFT, row * size, game.cols * size, size)
        draw_snowstorm(screen, box, size, seconds / WIND_SECONDS / 2, 12)
        # Blinks at the side the wind comes from
        if seconds % 0.5 < 0.3:
            pygame.draw.rect(screen, "#7FD0FF", (box.right - max(size // 12, 2), box.top, max(size // 12, 2), size))
    screen.set_clip(None)

# A soft orange light that is brightest around the fire plant in the middle
@lru_cache(maxsize=None)
def warm_glow(size):
    glow = pygame.Surface((size, size), pygame.SRCALPHA)
    for i in range(16):
        pygame.draw.circle(glow, (255, 150, 40, 12 + i * 9), (size // 2, size // 2), round(size / 2 * (1 - i / 17)))
    return glow

# Swells up and fades out again
def show_warmth(screen, box, size, strength):
    glow = warm_glow(box.width).copy()
    glow.set_alpha(round(255 * math.sin(math.pi * strength)))
    screen.blit(glow, box)

# A ring of drops that fly up, where water took a plant or a zombie
def show_splash(screen, box, size, strength):
    done = 1 - strength
    middle = pygame.Vector2(box.centerx, box.top + box.height * 0.72)
    ring = pygame.Rect(0, 0, round(size * (0.4 + 0.5 * done)), round(size * (0.14 + 0.14 * done)))
    ring.center = middle
    pygame.draw.ellipse(screen, WAVE_COLOUR, ring, 3)
    for i in range(7):
        side = (i - 3) / 3
        drop = middle + pygame.Vector2(side * size * 0.45 * done, -4 * done * (1 - done) * size * (0.65 - 0.3 * abs(side)))
        pygame.draw.circle(screen, WAVE_COLOUR, drop, size * 0.06)
        pygame.draw.circle(screen, WATER_COLOURS[0], drop, size * 0.035)

# Shines up when a plant gets plant food
def show_fed(screen, box, size, strength):
    glow = food_glow(round(size * 1.5)).copy()
    glow.set_alpha(round(255 * math.sin(math.pi * strength)))
    screen.blit(glow, glow.get_rect(center=box.center))

# Plant food that a zombie left, which floats up
def show_dropped_food(screen, box, size, strength):
    model = make_model(draw_food, size // 2).copy()
    model.set_alpha(round(255 * min(strength * 2, 1)))
    screen.blit(model, model.get_rect(center=(box.centerx - size // 5, box.centery - size * 0.5 * (1 - strength))))

# A big shot that falls from the sky
def show_falling_shot(screen, box, size, strength, plant_type):
    draw, width, _ = SHOT_MODELS.get(PLANT_NAMES[plant_type], PEA)
    model = make_model(draw, round(size * max(width * 1.8, 0.5)))
    screen.blit(model, model.get_rect(center=(box.centerx, box.centery - round(strength * 4 * size))))

# The shots of a plant that fly along the whole box and back, on its longer side
def show_flying_shots(screen, box, size, strength, plant_type):
    draw, width, _ = SHOT_MODELS.get(PLANT_NAMES[plant_type], PEA)
    model = make_model(draw, round(size * width * 1.3))
    for i in range(6):
        done = abs(((1 - strength) * 3 + i / 6) % 1 * 2 - 1)
        place = (box.left + done * box.width, box.centery) if box.width > box.height else (box.centerx, box.top + done * box.height)
        turned = pygame.transform.rotate(model, done * 900)
        screen.blit(turned, turned.get_rect(center=place))

# Spikes that stick out of the ground
def show_spikes(screen, box, size, strength):
    for i in range(box.width * 4 // size):
        x, height = box.left + (i + 0.5) * size / 4, size * (0.22 + 0.08 * math.sin(strength * 60 + i * 2))
        spike = [(x - size * 0.07, box.bottom - size * 0.1), (x, box.bottom - size * 0.1 - height), (x + size * 0.07, box.bottom - size * 0.1)]
        pygame.draw.polygon(screen, "#C9B27A", spike)
        pygame.draw.polygon(screen, BLACK, spike, 2)

# Something that rolls over the lawn. It is shown again in every tick.
def show_rolling_shot(screen, box, size, strength, plant_type):
    draw, _, _ = SHOT_MODELS.get(PLANT_NAMES[plant_type], PEA)
    model = pygame.transform.rotate(make_model(draw, size), -box.left * 2)
    screen.blit(model, model.get_rect(center=box.center))

# A light blue flash over the whole lawn
def show_frost_flash(screen, box, size, strength):
    shade = pygame.Surface(box.size, pygame.SRCALPHA)
    shade.fill((190, 232, 255, round(150 * strength)))
    screen.blit(shade, box)

# A dark cloud with lightning below it
def show_storm_cloud(screen, box, size, strength):
    for x, y, radius in ((0.28, 0.24, 0.16), (0.5, 0.18, 0.2), (0.72, 0.24, 0.16)):
        pygame.draw.circle(screen, BLACK, (box.left + x * size, box.top + y * size), radius * size + 3)
    for x, y, radius in ((0.28, 0.24, 0.16), (0.72, 0.24, 0.16), (0.5, 0.18, 0.2)):
        pygame.draw.circle(screen, "#56607E", (box.left + x * size, box.top + y * size), radius * size)
    show_lightning(screen, pygame.Rect(box.centerx, box.top + size * 0.36, 0, round(size * 0.4)), size, strength)

# A see-through wall of light over all rows
def draw_fields(screen, game, size):
    for col, field in game.fields.items():
        wall = pygame.Surface((size // 5, game.rows * size), pygame.SRCALPHA)
        wall.fill((90, 220, 255, 50 + round(110 * field.health / field.most)))
        x = LAWN_LEFT + (col + 1) * size - size // 5
        screen.blit(wall, (x, 0))
        pygame.draw.rect(screen, "#D8F8FF", (x, 0, size // 5, game.rows * size), 3)

# These also need to know which plant they come from
SHOT_EFFECTS = {"falling_shot": show_falling_shot, "flying_shots": show_flying_shots, "rolling_shot": show_rolling_shot}

# What Game.show can show. "strength" goes from 1 to 0 while it fades.
EFFECTS = {
    "blast": show_blast,
    "flames": show_flames,
    "gas": show_gas,
    "fumes": show_fumes,
    "beam": show_beam,
    "rainbow": show_rainbow,
    "shockwave": show_shockwave,
    "swipe": show_swipe,
    "lightning": show_lightning,
    "wind": show_wind,
    "pulse": show_pulse,
    "sparks": show_sparks,
    "cold_wind": show_cold_wind,
    "warmth": show_warmth,
    "splash": show_splash,
    "fed": show_fed,
    "dropped_food": show_dropped_food,
    "spikes": show_spikes,
    "frost_flash": show_frost_flash,
    "storm_cloud": show_storm_cloud
} | ZOMBIE_EFFECTS | ELEMENT_EFFECTS

# Fire, explosions and other things that only last a moment, over the plants and zombies
def draw_effects(screen, game, size):
    # Big ones go over the edge of the lawn
    screen.set_clip((LAWN_LEFT, 0, game.cols * size, game.rows * size))
    for effect in game.effects:
        box = pygame.Rect(LAWN_LEFT + round(effect.x * size), round(effect.y * size), round(effect.width * size), round(effect.height * size))
        # What a zombie shows is in the file of that zombie, which may have been taken away
        if effect.kind in SHOT_EFFECTS:
            SHOT_EFFECTS[effect.kind](screen, box, size, effect.ticks / effect.total, effect.type)
        elif effect.kind in EFFECTS:
            EFFECTS[effect.kind](screen, box, size, effect.ticks / effect.total)
    screen.set_clip(None)

# "progress" goes from 0 to 1 between the previous tick and the latest one. These two work out
# where something was at that moment, which gives the in-between frames.
def projectile_x(projectile, progress):
    return projectile.x - projectile.speed * TICK_SECONDS * (1 - progress)

def zombie_x(zombie, progress):
    return zombie.x if zombie.came_from is None else zombie.came_from + (zombie.x - zombie.came_from) * progress

# Where a zombie is that flies through the air: x, and the row, which is less the higher it is
def flight_position(zombie, progress):
    flight = zombie.flight
    done = min(max(1 - (flight.ticks + 1 - progress) / flight.total, 0), 1)
    x, row = (start + (end - start) * done for start, end in zip(flight.start, (zombie.x, zombie.row)))
    return x, row - flight.height * 4 * done * (1 - done)

def zombie_tint(zombie):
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
        y = projectile.y - 0.11 - projectile.rise * TICK_SECONDS * (1 - progress)
        if game.plant_types[projectile.type]["lobbed"]:
            flown = min(max((x - projectile.home) / ((projectile.aim - projectile.home) or 1), 0), 1)
            y -= LOB_HEIGHT * math.sin(math.pi * flown)
        
        draw, width, spins = SHOT_MODELS.get(game.plant_names[projectile.type], PEA)
        model = make_model(draw, round(width * size * projectile.size), *((projectile.look,) if projectile.look else ()))
        if spins:
            model = pygame.transform.rotate(model, -projectile.x * 240)
        elif projectile.speed < 0:
            model = pygame.transform.flip(model, True, False)
        screen.blit(model, model.get_rect(center=(LAWN_LEFT + round(x * size), round(y * size))))

def draw_zombies(screen, game, size, progress):
    seconds = game.seconds - (1 - progress) * TICK_SECONDS
    pose = int(seconds / CYCLE_SECONDS * POSES) % POSES
    for zombie in sorted(game.zombies + game.allies, key=lambda z: z.row):
        x, row = flight_position(zombie, progress) if zombie.flight else (zombie_x(zombie, progress), zombie.row)
        # Line the middle of the model up with the middle of the zombie's body
        centre_x = LAWN_LEFT + round((x + ZOMBIE_WIDTH / 2) * size)
        # Zombies that were shrunk still stand at the bottom of their row
        height = round(size * zombie_size(zombie.name) * (SHRUNK if zombie.weakness > 1 else 1))
        y = round((row + 1) * size) - height
        if zombie.flying:
            shadow = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.ellipse(shadow, (0, 0, 0, 70), (size * 0.22, size * 0.86, size * 0.56, size * 0.1))
            screen.blit(shadow, (centre_x - size // 2, zombie.row * size))
            y -= round(size * getattr(ZOMBIE_MODELS.get(zombie.name), "HOVER", 0.3))
        if zombie.food:
            glow = food_glow(round(height * 1.15))
            screen.blit(glow, glow.get_rect(center=(centre_x, y + height // 2)))
        still = zombie.frozen or zombie.stunned or zombie.blown or zombie.rising
        rule = game.zombie_types[zombie.name]["look"]
        # Zombies that come in two versions take turns by where they were made in the computer, which is as good as random
        look = Look(0 if still else pose, zombie.eating, zombie_tint(zombie), rule(game, zombie) if rule else 0, game.world, id(zombie) // 64 % 2)
        model = make_model(draw_zombie, height, zombie.name, look)
        if zombie.submerged:
            # Only a ripple and the top of its head are above the water
            screen.blit(model, (centre_x - height // 2, y + round(height * 0.62)), (0, 0, height, round(height * 0.3)))
            pygame.draw.arc(screen, WAVE_COLOUR, (centre_x - size * 0.3, (zombie.row + 0.86) * size, size * 0.6, size * 0.12), math.pi, 2 * math.pi, max(size // 40, 1))
            continue
        if zombie.charmed:
            model = pygame.transform.flip(model, True, False)
        if zombie.shielded:
            ring = pygame.Rect(0, 0, round(height * 0.9), height)
            ring.center = (centre_x, y + height // 2)
            pygame.draw.ellipse(screen, "#FF9BE8", ring, max(size // 30, 2))
        risen = 1 - (zombie.rising + 1 - progress) * TICK_SECONDS / RISE_SECONDS if zombie.rising else 1
        # In water it stands deeper, and its legs can't be seen. It walks in and out of it slowly.
        under = min(max((centre_x - LAWN_LEFT) / size - game.cols + shoreline(game, progress), 0) * 2, 1)
        if under and not zombie.flying and not zombie.flight:
            deep = round(WATER_DEPTH * height * under)
            y += deep
            screen.blit(model, (centre_x - height // 2, y), (0, 0, height, round(height * 0.92) - deep))
            ripple = pygame.Rect(0, 0, round(height * 0.62), round(height * 0.12))
            ripple.center = (centre_x, y - deep + round(height * 0.92))
            pygame.draw.arc(screen, WAVE_COLOUR, ripple, math.pi, 2 * math.pi, max(size // 40, 1))
        else:
            draw_rising(screen, model, (centre_x - height // 2, y), risen)
        if zombie.stunned and zombie.buttered:
            butter = make_model(draw_butter, height // 2)
            screen.blit(butter, butter.get_rect(center=(centre_x, y + height // 8)))
        elif zombie.stunned:
            # Stars that circle around its head
            for i in range(3):
                offset = pygame.Vector2(size * 0.24, 0).rotate(i * 120 + seconds * 200)
                star = make_model(draw_star, size // 6)
                screen.blit(star, star.get_rect(center=(centre_x + round(offset.x), y + height // 8 + round(offset.y / 3))))
        
        fraction = zombie.health / game.zombie_types[zombie.name]["max_health"]
        if fraction < 1:
            draw_health_bar(screen, centre_x, (zombie.row + 1) * size - 8, size // 2, fraction)

def draw_mowers(screen, game, size, progress):
    model = make_model(draw_mower, round(size * 0.53))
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
    if not game.level["sky_sun_amount"]:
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

# The suns that popped out for the AI: a list of (x, y, sun number, amount, when). This uses real time instead of game
# time, because at higher speeds they would be gone before anyone sees them.
def draw_popped_suns(screen, size, popped):
    now = pygame.time.get_ticks()
    for x, y, i, amount, time in popped:
        left = SUN_POP + SUN_REST + SUN_FLY - (now - time) / 1000
        if left > 0:
            x, y = LAWN_LEFT + x * size, y * size
            landing = (x + (0.25 - i * 0.5) * size, y + 0.35 * size)
            draw_moving_sun(screen, (x, y), landing, left, SUN_POP, size * 0.6, sun_size(amount, size), glow=True)

def draw_choice(screen, game, plant_type, card):
    stats = game.plant_types[plant_type]
    draw_box(screen, SUN_COLOUR if plant_type in game.chosen else CARD_COLOUR, card)
    model = plant_model(game.plant_names[plant_type], card.height - choice_text_height(card.width) - 6)
    screen.blit(model, model.get_rect(midtop=(card.centerx, card.top + 4)))
    if card.width >= NAME_WIDTH:
        draw_text(screen, stats["display_name"], 21, TEXT_DARK, center=(card.centerx, card.bottom - 35))
        draw_text(screen, str(stats["sun_cost"]), 30, TEXT_DARK, center=(card.centerx, card.bottom - 15))
    else:
        draw_text(screen, str(stats["sun_cost"]), 22, TEXT_DARK, center=(card.centerx, card.bottom - 11))

# Outlines the card under the mouse, and shows the name of the plant if the card has no room for it
def draw_hovered_choice(screen, name, card):
    pygame.draw.rect(screen, TEXT_LIGHT, card, 3)
    if card.width >= NAME_WIDTH:
        return
    label = pygame.Rect((0, 0), get_font(28).size(name)).inflate(16, 12)
    label.midbottom = (card.centerx, card.top - 2)
    # Above the first row it would cover the title
    if label.top < TITLE_HEIGHT:
        label.top = card.bottom + 2
    label.clamp_ip((LAWN_LEFT, 0, screen.get_width() - LAWN_LEFT, screen.get_height()))
    draw_box(screen, TEXT_LIGHT, label)
    draw_text(screen, name, 28, TEXT_DARK, center=label.center)

# How many zombies of each type are coming, in the middle of this space
def draw_upcoming_zombies(screen, game, space):
    counts = Counter(spawn["zombie"] for spawn in game.spawns)
    names = [name for name in game.zombie_types if counts[name]]
    # In two rows if there are many types
    lines = 1 if len(names) <= 5 else 2
    columns = -(-len(names) // lines)
    step = min(160, (space.width - 220) // columns)
    size = min((space.height - 8) // lines, step - 52)
    left = space.centerx - (210 + step * columns) // 2
    draw_text(screen, "Zombies in this level", 28, TEXT_LIGHT, midleft=(left, space.centery))
    for i, name in enumerate(names):
        line, column = divmod(i, columns)
        x, y = left + 210 + step * column, space.top + (2 * line + 1) * space.height // (2 * lines)
        model = make_model(draw_zombie, size, name, Look(world=game.world))
        screen.blit(model, model.get_rect(midleft=(x, y)))
        draw_text(screen, f"x {counts[name]}", 34 if lines == 1 else 26, TEXT_LIGHT, midleft=(x + size, y))

# What makes a level special, as {name in the level: text for the plant chooser}
SPECIAL_LEVELS = {
    "night": "Night: no sun falls from the sky, and Sunflowers stay at home.",
    "graves": "Graves stop straight shots. Grave Buster removes them.",
    "water": "Water: it comes and goes, and most plants need a Lily Pad there.",
    "wind": "Cold winds freeze plants. Fire plants and Hot Potato melt the ice.",
    "jams": "The music makes zombies faster or slower, and some of them only use their talent during their own music."
}

# Shown before the level starts: the plants to choose from, and which zombies are coming
def draw_chooser(screen, game, playing):
    shade = pygame.Surface((screen.get_width() - LAWN_LEFT, screen.get_height()), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 140))
    screen.blit(shade, (LAWN_LEFT, 0))
    middle = (LAWN_LEFT + screen.get_width()) // 2
    title = "Choose your plants" if playing else "The AI is choosing its plants"
    if game.world in WORLD_NAMES:
        title = f"{WORLD_NAMES[game.world]}: {title[0].lower() if playing else title[0]}{title[1:]}"
    texts = SPECIAL_LEVELS | {name: model.ABOUT for name, model in ELEMENT_MODELS.items() if hasattr(model, "ABOUT")}
    special = [text for name, text in texts.items() if name in game.level]
    draw_text(screen, f"{title} ({len(game.chosen)}/{game.slots})", 52, TEXT_LIGHT, center=(middle, 26 if special else 38))
    # Smaller letters when there is a lot to say
    special = "   ".join(special)
    letters = next((number for number in range(24, 14, -1) if get_font(number).size(special)[0] < screen.get_width() - LAWN_LEFT - 20), 14)
    draw_text(screen, special, letters, SUN_COLOUR, center=(middle, 56))
    
    bar = pygame.Rect(LAWN_LEFT, screen.get_height() - UPCOMING_HEIGHT, screen.get_width() - LAWN_LEFT, UPCOMING_HEIGHT)
    draw_box(screen, SIDEBAR_COLOUR, bar)
    if playing:
        button = start_button(screen)
        draw_box(screen, SUN_COLOUR if game.chosen else SLOT_COLOUR, button)
        draw_text(screen, "Start the level", 36, TEXT_DARK if game.chosen else TEXT_FAINT, center=button.center)
        # The zombies use what is left of the bar
        bar.width = button.left - bar.left
    draw_upcoming_zombies(screen, game, bar)
    
    cards = choice_cards(screen, game)
    for plant_type, card in cards.items():
        draw_choice(screen, game, plant_type, card)
    # Last, because the name can lie over other cards
    hovered = choice_at(screen, game, pygame.mouse.get_pos())
    if hovered is not None:
        draw_hovered_choice(screen, game.plant_types[hovered]["display_name"], cards[hovered])

# "message" is a text and when it appeared, in milliseconds of real time
def draw_message(screen, game, size, message):
    text, time = message
    left = MESSAGE_SECONDS - (pygame.time.get_ticks() - time) / 1000
    if left > 0:
        label = message_label(text)
        label.set_alpha(round(255 * min(left / MESSAGE_FADE, 1)))
        screen.blit(label, label.get_rect(center=(LAWN_LEFT + game.cols * size // 2, game.rows * size // 2)))

def draw_result(screen, game):
    shade = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 140))
    screen.blit(shade, (0, 0))
    text = "LEVEL COMPLETE!" if game.status == WON else "THE ZOMBIES GOT IN!"
    if game.status != WON:
        for name, rules in CHALLENGES.items():
            if name in game.level and any(rules[moment] and rules[moment](game) for moment in ("lost", "unmet")) and hasattr(ELEMENT_MODELS[name], "LOST"):
                text = ELEMENT_MODELS[name].LOST
    centre = pygame.Vector2(screen.get_rect().center)
    draw_text(screen, text, 100 if len(text) < 24 else 80, TEXT_LIGHT, center=centre)
    draw_text(screen, "Click the lawn or press R to start again", 40, TEXT_LIGHT, center=centre + (0, 70))

# Outlines the cell under the mouse, with a faint preview of the plant if it can go there
def draw_selected(screen, game, size, selected):
    cell = cell_at(game, size, pygame.mouse.get_pos())
    if selected is None or cell is None:
        return

    row, col = cell
    corner = (LAWN_LEFT + col * size, row * size)
    if selected == FOOD:
        # Green where it can be used
        if game.can_feed(row, col):
            screen.blit(food_glow(size), corner)
    elif selected == AIM:
        pygame.draw.circle(screen, REMOVED_COLOUR, (corner[0] + size // 2, corner[1] + size // 2), size // 3, 6)
        for x, y in ((1, 0), (0, 1)):
            middle = pygame.Vector2(corner) + (size / 2, size / 2)
            pygame.draw.line(screen, REMOVED_COLOUR, middle - pygame.Vector2(x, y) * size * 0.45, middle + pygame.Vector2(x, y) * size * 0.45, 6)
    elif selected == CART:
        for (cart_row, cart_col), tile in game.tiles.items():
            if tile.kind == "rail" and cart_col == col:
                pygame.draw.rect(screen, SUN_COLOUR, (LAWN_LEFT + col * size, cart_row * size, size, size), 3)
    elif selected != SHOVEL and game.can_place(row, col, selected):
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

def draw_night(screen, game, size):
    shade = pygame.Surface((MOWER_STRIP + game.cols * size, game.rows * size), pygame.SRCALPHA)
    shade.fill(NIGHT_COLOUR)
    screen.blit(shade, (SIDEBAR_WIDTH, 0))

# A thin layer of snow, with a few heaps that are always in the same places. Only made once per size.
@lru_cache(maxsize=None)
def snow_layer(rows, cols, size):
    snow = pygame.Surface((MOWER_STRIP + cols * size, rows * size), pygame.SRCALPHA)
    snow.fill(SNOW_COLOUR)
    chance = random.Random(1)
    for row in range(rows):
        for col in range(cols):
            if chance.random() < 0.4:
                x, y = MOWER_STRIP + (col + chance.uniform(0.2, 0.8)) * size, (row + chance.choice((0.1, 0.93))) * size
                for side in (-1, 0, 1):
                    pygame.draw.circle(snow, SNOW_HEAP, (x + side * size * 0.1, y), size * (0.07 if side else 0.1))
    return snow

# Everything on the lawn, from bottom to top. The window with all training games uses this too.
def draw_pieces(screen, game, size, progress):
    draw_water(screen, game, size, progress)
    if "night" in game.level:
        draw_night(screen, game, size)
    if "wind" in game.level:
        screen.blit(snow_layer(game.rows, game.cols, size), (SIDEBAR_WIDTH, 0))
    draw_tiles(screen, game, size)
    draw_ground(screen, game, size)
    draw_elements(screen, game, size, progress, "draw")
    draw_graves(screen, game, size, progress)
    # Peas start behind their own plant, so they appear to come out of the snout. Then they fly over other plants.
    draw_projectiles(screen, game, size, progress, leaving=True)
    draw_plants(screen, game, size)
    draw_fields(screen, game, size)
    draw_projectiles(screen, game, size, progress, leaving=False)
    draw_mowers(screen, game, size, progress)
    draw_zombies(screen, game, size, progress)
    draw_elements(screen, game, size, progress, "draw_over")
    draw_effects(screen, game, size)
    draw_wind_warning(screen, game, size, progress)

def human_renderer(screen, game, size, controls, removed, real_seconds, progress=1.0, popped=(), message=None, player_name=""):
    # The game stops moving once it is over
    if game.status != PLAYING:
        progress = 1.0
    
    draw_lawn(screen, game.rows, game.cols, size, game.world)
    draw_pieces(screen, game, size, progress)
    draw_removed(screen, size, removed)
    draw_progress(screen, game, size)
    draw_sidebar(screen, game, controls, real_seconds, player_name)
    if game.status in (PLAYING, PLANNING):
        if game.status == PLANNING:
            button = zombies_button(game, size)
            draw_box(screen, SUN_COLOUR if controls.playing else SLOT_COLOUR, button)
            draw_text(screen, "Send for the zombies" if controls.playing else "The AI is planting first", 32, TEXT_DARK if controls.playing else TEXT_LIGHT, center=button.center)
        draw_selected(screen, game, size, controls.selected)
        if controls.selected == FOOD:
            pygame.draw.rect(screen, SUN_COLOUR, food_box(game, size).inflate(6, 6), 4)
        draw_suns(screen, game, size, progress)
        draw_popped_suns(screen, size, popped)
        if message and controls.speed < MESSAGE_SPEED_LIMIT:
            draw_message(screen, game, size, message)
    elif game.status == CHOOSING:
        draw_chooser(screen, game, controls.playing)
    else:
        draw_result(screen, game)
    
    pygame.display.flip()
