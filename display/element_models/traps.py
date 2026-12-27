import pygame

ABOUT = "Traps burn their row or send a boulder down their column."

def stone(canvas):
    pygame.draw.circle(canvas, "#5E5A48", (100, 100), 88)
    pygame.draw.circle(canvas, "#A39C7C", (100, 100), 80)
    pygame.draw.circle(canvas, "#7E785E", (100, 100), 66)

def draw_flame(canvas):
    stone(canvas)
    pygame.draw.polygon(canvas, "#4FE07A", ((100, 42), (128, 84), (138, 118), (120, 146), (80, 146), (62, 118), (74, 86), (86, 98)))
    pygame.draw.polygon(canvas, "#D6FFE0", ((102, 90), (118, 122), (108, 140), (90, 140), (82, 122)))

def draw_boulder(canvas):
    stone(canvas)
    pygame.draw.circle(canvas, "#D9D2B4", (100, 100), 44)
    for start, end in (((78, 82), (98, 98)), ((98, 98), (92, 122)), ((112, 74), (124, 96))):
        pygame.draw.line(canvas, "#7E785E", start, end, 7)

def show_green_flames(screen, box, size, strength):
    for i in range(int(box.width // (size // 2))):
        x, height = box.x + (i + 0.5) * size / 2, size * (0.5 + 0.45 * strength) * (1 if i % 2 else 0.75)
        for colour, part in (("#2FA85A", 1), ("#6CF08F", 0.7), ("#E3FFE9", 0.35)):
            tall = height * part
            pygame.draw.polygon(screen, colour, ((x, box.bottom - tall), (x + size * 0.26 * part, box.bottom), (x - size * 0.26 * part, box.bottom)))

def show_boulder(screen, box, size, strength):
    middle, radius = (box.centerx, box.y + round(box.height * (1.5 - strength))), round(size * 0.85)
    pygame.draw.circle(screen, "#3F3A2C", middle, radius)
    pygame.draw.circle(screen, "#9A9272", middle, radius - 5)
    for i in range(4):
        spot = pygame.Vector2(radius * 0.5, 0).rotate(i * 90 - strength * 90)
        pygame.draw.circle(screen, "#7E785E", (middle[0] + round(spot.x), middle[1] + round(spot.y)), radius // 6)

TILES = {"flame": draw_flame, "boulder": draw_boulder}
EFFECTS = {"green_flames": show_green_flames, "boulder": show_boulder}
