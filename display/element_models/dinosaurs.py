"""The dinosaurs look to the left, or to the right once Perfume-shroom has charmed them. Then their eyes are hearts."""
from functools import lru_cache
import math
import pygame
from display.plant_models.shared import draw_eyes

ABOUT = "Dinosaurs help the zombies. Perfume-shroom charms them."

# How many tiles wide and high their drawings are
SCALE = 1.5

def eye(canvas, x, y, radius, charmed):
    if not charmed:
        draw_eyes(canvas, (x, y, radius), look=(-1, 0))
        return
    for side in (-0.5, 0.5):
        pygame.draw.circle(canvas, "#FF5FA2", (x + side * radius, y - radius * 0.3), radius * 0.68)
    pygame.draw.polygon(canvas, "#FF5FA2", ((x - radius * 1.1, y), (x + radius * 1.1, y), (x, y + radius * 1.2)))

def legs(canvas, colour, swing, *places):
    for i, (x, top, width) in enumerate(places):
        step = swing * (8 if i % 2 else -8)
        pygame.draw.rect(canvas, colour, (x + step, top, width, 186 - top), border_radius=width // 3)
        pygame.draw.ellipse(canvas, colour, (x + step - 10, 172, width + 14, 18))

def raptor(canvas, swing, charmed):
    pygame.draw.polygon(canvas, "#3F8F8A", ((110, 92), (196, 60), (128, 132)))
    legs(canvas, "#2F6E6A", swing, (84, 120, 15), (112, 118, 15))
    pygame.draw.ellipse(canvas, "#4FAFA8", (62, 80, 84, 60))
    pygame.draw.polygon(canvas, "#4FAFA8", ((64, 110), (52, 52), (78, 44), (104, 88)))
    pygame.draw.ellipse(canvas, "#4FAFA8", (14, 34, 70, 34))
    pygame.draw.polygon(canvas, "#E8743B", ((56, 38), (82, 14), (88, 34), (102, 40), (82, 58)))
    for x in (92, 112, 132):
        pygame.draw.line(canvas, "#2F6E6A", (x, 84), (x - 6, 104), 7)
    pygame.draw.line(canvas, "#2F6E6A", (66, 110), (44, 124), 9)
    eye(canvas, 58, 46, 11, charmed)

def stegosaurus(canvas, swing, charmed):
    for x, y, tall in ((58, 84, 34), (84, 66, 46), (114, 64, 48), (142, 84, 34)):
        pygame.draw.polygon(canvas, "#E0803A", ((x - 18, y + 12), (x, y - tall), (x + 18, y + 12)))
    pygame.draw.polygon(canvas, "#7E9A45", ((130, 96), (196, 104), (136, 144)))
    # The spikes on its tail
    for x in (172, 186):
        pygame.draw.polygon(canvas, "#F1E7CF", ((x - 6, 108), (x + 8, 74), (x + 8, 108)))
    legs(canvas, "#64803A", swing, (62, 126, 22), (90, 128, 22), (120, 126, 22))
    pygame.draw.ellipse(canvas, "#8FAE50", (42, 72, 116, 80))
    pygame.draw.ellipse(canvas, "#8FAE50", (6, 100, 62, 38))
    eye(canvas, 36, 112, 10, charmed)

def pterodactyl(canvas, swing, charmed):
    lift = 34 * swing
    for side in (-1, 1):
        pygame.draw.polygon(canvas, "#8C5B9E", ((100, 82), (100 + side * 94, 62 - lift), (100 + side * 60, 92 - lift / 2), (100 + side * 26, 122)))
    pygame.draw.ellipse(canvas, "#A877BB", (76, 66, 52, 76))
    pygame.draw.polygon(canvas, "#F0B64A", ((14, 74), (74, 42), (74, 74)))
    pygame.draw.polygon(canvas, "#D9603F", ((92, 40), (146, 18), (104, 64)))
    pygame.draw.circle(canvas, "#A877BB", (84, 56), 26)
    for x in (90, 112):
        pygame.draw.line(canvas, "#F0B64A", (x, 136), (x - 4, 164), 7)
    eye(canvas, 78, 52, 12, charmed)

def t_rex(canvas, swing, charmed):
    pygame.draw.polygon(canvas, "#8F4A35", ((120, 86), (198, 92), (130, 142)))
    legs(canvas, "#7A3D2B", swing, (88, 118, 26), (124, 116, 26))
    pygame.draw.ellipse(canvas, "#B05F43", (66, 66, 92, 84))
    pygame.draw.ellipse(canvas, "#E2B48C", (66, 92, 48, 54))
    pygame.draw.rect(canvas, "#B05F43", (8, 18, 96, 58), border_radius=22)
    pygame.draw.rect(canvas, "#8F4A35", (10, 56, 70, 20), border_radius=9)
    for x in (18, 34, 50, 66):
        pygame.draw.polygon(canvas, "#FFFFFF", ((x - 6, 55), (x + 6, 55), (x, 67)))
    pygame.draw.line(canvas, "#7A3D2B", (78, 102), (56, 112), 10)
    eye(canvas, 66, 36, 12, charmed)

def ankylosaurus(canvas, swing, charmed):
    pygame.draw.line(canvas, "#6F6A4A", (136, 126), (180, 102), 16)
    pygame.draw.circle(canvas, "#C9BE95", (180, 98), 20)
    legs(canvas, "#6F6A4A", swing, (56, 138, 20), (86, 140, 20), (116, 138, 20))
    pygame.draw.ellipse(canvas, "#8D8760", (34, 84, 120, 76))
    pygame.draw.ellipse(canvas, "#B7A56C", (42, 76, 104, 48))
    for x, y in ((58, 82), (82, 72), (106, 72), (130, 82)):
        pygame.draw.polygon(canvas, "#F1E7CF", ((x - 9, y + 10), (x, y - 14), (x + 9, y + 10)))
    pygame.draw.ellipse(canvas, "#8D8760", (4, 106, 54, 40))
    eye(canvas, 32, 118, 10, charmed)

DRAWINGS = {"raptor": raptor, "stegosaurus": stegosaurus, "pterodactyl": pterodactyl, "t_rex": t_rex, "ankylosaurus": ankylosaurus}

@lru_cache(maxsize=256)
def dinosaur_model(kind, size, pose, charmed):
    canvas = pygame.Surface((200, 200), pygame.SRCALPHA)
    DRAWINGS[kind](canvas, math.cos(pose * math.pi / 4), charmed)
    from display.renderer import add_outline    # renderer.py imports this file
    model = pygame.transform.smoothscale(add_outline(canvas), (round(size * SCALE), round(size * SCALE)))
    return pygame.transform.flip(model, True, False) if charmed else model

def draw_over(screen, game, size, progress, left):
    for dinosaur in game.dinosaurs:
        came_from = dinosaur.x if dinosaur.came_from is None else dinosaur.came_from
        x = came_from + (dinosaur.x - came_from) * progress
        # Its legs move with it, and wings always do
        pose = int(game.ticks if dinosaur.kind == "pterodactyl" else x * 8) % 8
        model = dinosaur_model(dinosaur.kind, size, pose, dinosaur.charmed)
        lift = 0.35 * size if dinosaur.kind == "pterodactyl" else 0
        y = (dinosaur.row + 1) * size - model.get_height() - lift
        screen.blit(model, (left + x * size - model.get_width() / 2, max(y, 0)))

# Rings of sound along the row
def show_roar(screen, box, size, strength):
    for i in range(6):
        x = box.right - ((1 - strength) * 1.2 + i * 0.12) * box.width
        if x > box.x:
            pygame.draw.arc(screen, "#FFE2A8", (x, box.y + size * 0.1, size * 0.5, size * 0.8), math.pi / 2, math.pi * 1.5, 5)

EFFECTS = {"roar": show_roar}
