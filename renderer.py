import math
import random
from collections import Counter
from functools import lru_cache
import pygame
from game import BLAST_SECONDS, CHOOSING, MOWER_SPEED, MOWER_WIDTH, PLAYING, SEED_SLOTS, SUN_FALL, SUN_FLY, SUN_HOP, SUN_POP, WON, ZOMBIE_WIDTH, TICK_SECONDS, to_ticks
from plant_models import PLANT_MODELS
from plant_models.shared import BLACK, PEA_GREEN, SUN_COLOUR, draw_eyes, draw_unknown_plant

LAWN_ONE = pygame.Color("#8DB63A")
LAWN_TWO = pygame.Color("#6E9A2C")
SIDEBAR_COLOUR = pygame.Color("#5A3A1E")
CARD_COLOUR = pygame.Color("#E8D9A8")
TEXT_LIGHT = pygame.Color("#FFF6D6")
TEXT_DARK = pygame.Color("#33220F")
TEXT_FAINT = pygame.Color("#A08A62")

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

# Above and below the cards to choose plants from: the title, and the bar with the upcoming zombies
TITLE_HEIGHT = 70
UPCOMING_HEIGHT = 112
CHOICE_GAP = 6
# Cards that are at least this wide have room for the name of the plant
NAME_WIDTH = 130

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

# How long a sun lies still before it is collected for the AI, in seconds of game time
SUN_REST = 0.6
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

# A blast and Snapdragon's fire are drawn over 3 x 3 cells and 3 x 2 cells
def draw_blast(canvas):
    for radius, colour in ((96, "#E8452A"), (74, "#F7922E"), (48, "#FFE27A")):
        for i in range(8):
            pygame.draw.circle(canvas, colour, pygame.Vector2(100, 100) + pygame.Vector2(radius * 0.62, 0).rotate(i * 45), radius * 0.36)
        pygame.draw.circle(canvas, colour, (100, 100), radius * 0.7)

def draw_flames(canvas):
    for y in (34, 100, 166):
        for x, radius in ((30, 16), (74, 24), (124, 30), (170, 24)):
            pygame.draw.circle(canvas, "#F0562A", (x, y), radius)
            pygame.draw.circle(canvas, "#FFC63B", (x - 4, y), radius * 0.55)

def draw_butter(canvas):
    pygame.draw.polygon(canvas, "#FFE88A", [(40, 120), (70, 70), (170, 70), (150, 120)])
    pygame.draw.rect(canvas, "#F7D34A", (40, 118, 110, 34))

# What Bloomerang throws, in the colour of its petals
def draw_boomerang(canvas):
    pygame.draw.lines(canvas, "#E8752A", False, [(50, 30), (130, 100), (50, 170)], 44)
    for point in ((50, 30), (130, 100), (50, 170)):
        pygame.draw.circle(canvas, "#E8752A", point, 22)
    pygame.draw.lines(canvas, "#FFD08A", False, [(54, 42), (118, 100), (54, 158)], 10)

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

# Zombies face left. The pose counts from 0 to POSES - 1 to animate the walking and chewing.
def draw_zombie(canvas, hat, pose, eating, frozen=False):
    skin, suit, trousers = ("#BFE6F5", "#6E9DB8", "#5A7FA6") if frozen else ("#B9C4AE", "#6B4A35", "#3E4A66")
    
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

# A fist stays stretched out for this long after a punch, and fire stays visible for this long, in seconds
PUNCH_SECONDS = 0.2
FLAME_SECONDS = 0.4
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

# Room for the text under the picture on a card of this width: the sun cost, and the name if it fits
def choice_text_height(width):
    return 44 if width >= NAME_WIDTH else 20

# The cards to choose plants from before the level starts, as {plant number: box}.
# The more plants there are, the smaller the cards, so all of them always fit without scrolling.
def choice_cards(screen, game):
    count = len(game.plant_types)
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
    for i in range(count):
        row, col = divmod(i, per_row)
        cards[i] = pygame.Rect(grid.x + col * (width + CHOICE_GAP), grid.y + row * (height + CHOICE_GAP), width, height)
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
        stats, details = game.plant_types[plant.type], ()
        if stats["range"] == "close" and plant.timer > to_ticks(stats["attack_interval"] - PUNCH_SECONDS):
            details = (plant.side,)
        elif (stats["sleep_time"] or stats["manual"]) and plant.timer > 0:
            details = (1,)
        screen.blit(plant_model(game.plant_names[plant.type], size, *details), (x, y))
        
        fraction = plant.health / game.plant_types[plant.type]["max_health"]
        if fraction < 1:
            draw_health_bar(screen, x + size // 2, y + size - 10, size // 2, fraction)

# Fire and explosions, over the plants and zombies
def draw_effects(screen, game, size):
    for plant in game.plants:
        stats = game.plant_types[plant.type]
        if stats["thaws"] and not stats["fuse_time"] and plant.timer > to_ticks(stats["attack_interval"] - FLAME_SECONDS):
            flames = pygame.transform.scale(make_model(draw_flames, 3 * size), (2 * size, 3 * size))
            flames.set_alpha(190)
            screen.blit(flames, (LAWN_LEFT + (plant.col + 1) * size, (plant.row - 1) * size))
    for blast in game.blasts:
        model = make_model(draw_blast, 3 * size).copy()
        model.set_alpha(round(230 * blast.ticks / to_ticks(BLAST_SECONDS)))
        screen.blit(model, (LAWN_LEFT + (blast.col - 1) * size, (blast.row - 1) * size))

# "progress" goes from 0 to 1 between the previous tick and the latest one. These two work out
# where something was at that moment, which gives the in-between frames.
def projectile_x(projectile, progress):
    return projectile.x - projectile.speed * TICK_SECONDS * (1 - progress)

def zombie_x(game, zombie, progress):
    if zombie.eating or zombie.frozen:
        return zombie.x
    return zombie.x + game.zombie_types[zombie.name]["speed"] * TICK_SECONDS * (1 - progress)

def draw_projectiles(screen, game, size, progress):
    for projectile in game.projectiles:
        # Level with the peashooter's snout
        x = projectile_x(projectile, progress)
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
    for zombie in sorted(game.zombies, key=lambda z: z.row):
        # Line the middle of the model up with the middle of the zombie's body
        centre_x = LAWN_LEFT + round((zombie_x(game, zombie, progress) + ZOMBIE_WIDTH / 2) * size)
        y = zombie.row * size
        screen.blit(make_model(draw_zombie, size, zombie.name, 0 if zombie.frozen else pose, zombie.eating, zombie.frozen > 0 and not zombie.buttered), (centre_x - size // 2, y))
        if zombie.buttered and zombie.frozen:
            butter = make_model(draw_butter, size // 2)
            screen.blit(butter, butter.get_rect(center=(centre_x, y + size // 8)))
        
        fraction = zombie.health / game.zombie_types[zombie.name]["max_health"]
        if fraction < 1:
            draw_health_bar(screen, centre_x, y + size - 8, size // 2, fraction)

def draw_mowers(screen, game, size, progress):
    model = make_model(draw_mower, round(MOWER_STRIP * 0.95))
    for mower in game.mowers:
        if mower is not None:
            x = mower.x - (MOWER_SPEED * TICK_SECONDS * (1 - progress) if mower.moving else 0)
            screen.blit(model, model.get_rect(center=(LAWN_LEFT + round((x + MOWER_WIDTH / 2) * size), round((mower.row + 0.6) * size))))

def draw_sun_at(screen, centre, size):
    model = make_model(draw_sun, size)
    screen.blit(model, model.get_rect(center=(round(centre[0]), round(centre[1]))))

# Moves a sun from where it appears, to where it lands, then to the counter.
# "left" is the seconds until the game adds this sun, and "hop" is how high it jumps on the way.
def draw_moving_sun(screen, start, landing, left, travel_time, hop, size):
    start, landing = pygame.Vector2(start), pygame.Vector2(landing)
    if left < SUN_FLY:
        position = landing.lerp(SUN_COUNTER, 1 - left / SUN_FLY)
    else:
        progress = min(1 - (left - SUN_FLY - SUN_REST) / travel_time, 1)
        if progress < 0:
            return
        position = start.lerp(landing, progress)
        position.y -= hop * 4 * progress * (1 - progress)
    draw_sun_at(screen, position, size // 2)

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
        draw_sun_at(screen, position, size // 2)

# The suns that are collected for the AI. The timers in the game already say when the next ones are due,
# so the animations are worked out from them, and end when the game adds the sun to the counter.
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
    draw_moving_sun(screen, (x, -size / 2), (x, y), (interval - 1 - passed) * TICK_SECONDS + extra, SUN_FALL, 0, size)
    
    for plant in game.plants:
        stats = game.plant_types[plant.type]
        if stats["sun_amount"]:
            # The timer has already restarted if the sun was added in this tick
            left = 0 if plant.made_sun else plant.timer
            x, y = LAWN_LEFT + plant.col * size, plant.row * size
            start, landing = (x + size * 0.5, y + size * 0.4), (x + size * 0.75, y + size * 0.75)
            # One sun for every 50, next to each other
            for i in range(stats["sun_amount"] // 50):
                draw_moving_sun(screen, start, (landing[0] - i * size * 0.5, landing[1]), left * TICK_SECONDS + extra, SUN_POP, size * SUN_HOP, size)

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
    # Smaller and closer together if there are many types
    step = min(160, (space.width - 220) // len(names))
    size = min(100, step - 60)
    x = space.centerx - (210 + step * len(names)) // 2
    draw_text(screen, "Zombies in this level", 28, TEXT_LIGHT, midleft=(x, space.centery))
    x += 210
    for name in names:
        model = make_model(draw_zombie, size, name, 0, False, False)
        screen.blit(model, model.get_rect(midleft=(x, space.centery)))
        draw_text(screen, f"x {counts[name]}", 34, TEXT_LIGHT, midleft=(x + size - 4, space.centery))
        x += step

# Shown before the level starts: the plants to choose from, and which zombies are coming
def draw_chooser(screen, game, playing):
    shade = pygame.Surface((screen.get_width() - LAWN_LEFT, screen.get_height()), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 140))
    screen.blit(shade, (LAWN_LEFT, 0))
    middle = (LAWN_LEFT + screen.get_width()) // 2
    title = "Choose your plants" if playing else "The AI is choosing its plants"
    draw_text(screen, f"{title} ({len(game.chosen)}/{game.slots})", 52, TEXT_LIGHT, center=(middle, 38))
    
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

def human_renderer(screen, game, size, controls, removed, real_seconds, progress=1.0):
    # The game stops moving once it is over
    if game.status != PLAYING:
        progress = 1.0
    
    draw_lawn(screen, game.rows, game.cols, size)
    # Peas go behind the plants, so they appear to come out of the snout
    draw_projectiles(screen, game, size, progress)
    draw_plants(screen, game, size)
    draw_mowers(screen, game, size, progress)
    draw_zombies(screen, game, size, progress)
    draw_effects(screen, game, size)
    draw_removed(screen, size, removed)
    draw_sidebar(screen, game, controls, real_seconds)
    if game.status == PLAYING:
        draw_selected(screen, game, size, controls.selected)
        draw_suns(screen, game, size, progress)
    elif game.status == CHOOSING:
        draw_chooser(screen, game, controls.playing)
    else:
        draw_result(screen, game)
    
    pygame.display.flip()
