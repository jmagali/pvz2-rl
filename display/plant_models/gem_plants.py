"""Drawings of the plants that cost gems."""
import pygame
from display.plant_models.shared import BLACK, LEAF, draw_ball, draw_eyes, draw_mushroom, draw_pult_arm, draw_stem

def draw_squash(canvas):
    pygame.draw.polygon(canvas, "#B9C43C", [(66, 58), (134, 58), (174, 146), (152, 182), (48, 182), (26, 146)])
    pygame.draw.circle(canvas, "#B9C43C", (100, 66), 36)
    pygame.draw.line(canvas, "#6B4A25", (100, 36), (118, 18), 16)
    pygame.draw.ellipse(canvas, "#6B4A25", (76, 28, 48, 18))
    for x in (24, 128):
        pygame.draw.ellipse(canvas, "#B9C43C", (x, 116, 48, 66))
    for start, end in (((78, 52), (54, 172)), ((122, 52), (146, 172))):
        pygame.draw.line(canvas, "#97A32C", start, end, 6)
    draw_eyes(canvas, (80, 104, 17), (122, 104, 17), look=(1, 0))
    pygame.draw.line(canvas, "#55631C", (56, 78), (94, 92), 10)
    pygame.draw.line(canvas, "#55631C", (146, 78), (108, 92), 10)

def draw_jalapeno(canvas):
    pygame.draw.line(canvas, LEAF, (112, 42), (134, 20), 13)
    pygame.draw.polygon(canvas, "#D8242C", [(66, 60), (146, 60), (146, 118), (120, 160), (72, 184), (46, 184), (62, 144)])
    pygame.draw.circle(canvas, "#D8242C", (106, 70), 40)
    pygame.draw.line(canvas, "#F0655C", (78, 122), (72, 152), 9)
    pygame.draw.ellipse(canvas, "#3F8F35", (70, 26, 74, 32))
    draw_eyes(canvas, (90, 86, 16), (126, 86, 16), look=(1, 0))
    pygame.draw.line(canvas, "#7D1218", (70, 62), (102, 74), 8)
    pygame.draw.line(canvas, "#7D1218", (144, 62), (114, 74), 8)

def draw_hypno_shroom(canvas):
    draw_mushroom(canvas, "#D36BD0", stalk="#F3E4EC")
    # A spiral on its cap
    points = [pygame.Vector2(100, 56) + pygame.Vector2(3 + i * 1.05, 0).rotate(i * 30) for i in range(26)]
    pygame.draw.lines(canvas, "#FFE36B", False, points, 7)
    for x, y in ((42, 84), (158, 84)):
        pygame.draw.circle(canvas, "#FFE36B", (x, y), 11)

# "cracked" is 1 once it lost half of its health
def draw_pea_nut(canvas, cracked=0):
    pygame.draw.rect(canvas, "#D9A45B", (110, 58, 62, 38))
    pygame.draw.rect(canvas, "#9C6A30", (162, 50, 18, 54), border_radius=6)
    pygame.draw.circle(canvas, "#D9A45B", (88, 72), 52)
    pygame.draw.ellipse(canvas, "#D9A45B", (30, 86, 116, 98))
    for x in (56, 88, 120):
        pygame.draw.line(canvas, "#B9823C", (x, 126), (x, 170), 5)
    pygame.draw.line(canvas, "#B9823C", (44, 148), (132, 148), 5)
    if cracked:
        pygame.draw.lines(canvas, "#6B431B", False, [(44, 48), (60, 62), (50, 78), (66, 96)], 7)
        pygame.draw.lines(canvas, "#6B431B", False, [(136, 124), (112, 134), (118, 152), (96, 166)], 7)
    draw_eyes(canvas, (82, 66, 16), (118, 66, 16), look=(1, 0))

def draw_homing_thistle(canvas):
    draw_stem(canvas)
    pygame.draw.polygon(canvas, "#4E8F3C", [(94, 170), (30, 150), (48, 134), (18, 118), (60, 118), (100, 152)])
    pygame.draw.polygon(canvas, "#4E8F3C", [(106, 170), (170, 150), (152, 134), (182, 118), (140, 118), (100, 152)])
    for angle in range(-60, 61, 20):
        tip = pygame.Vector2(100, 84) + pygame.Vector2(0, -60).rotate(angle)
        pygame.draw.line(canvas, "#B565D9", (100, 80), tip, 15)
        pygame.draw.circle(canvas, "#DDA0F2", tip, 8)
    for angle in range(0, 360, 30):
        spike = pygame.Vector2(0, -52).rotate(angle)
        side = pygame.Vector2(9, 0).rotate(angle)
        pygame.draw.polygon(canvas, "#4E8F3C", [spike + (100, 102), spike * 0.6 + side + (100, 102), spike * 0.6 - side + (100, 102)])
    pygame.draw.circle(canvas, "#7DB356", (100, 102), 40)
    draw_eyes(canvas, (84, 100, 15), (116, 100, 15))

# "haunting" is 1 from the first zombie it hurts until it explodes
def draw_ghost_pepper(canvas, haunting=0):
    skin = "#F2A0D8" if haunting else "#D9CDF2"
    pygame.draw.line(canvas, "#6E8F6A", (100, 42), (84, 20), 12)
    pygame.draw.circle(canvas, skin, (100, 82), 50)
    # Its tail ends in wisps, because it floats
    pygame.draw.polygon(canvas, skin, [(50, 84), (150, 84), (146, 132), (164, 158), (128, 150), (112, 182), (92, 152), (64, 168), (60, 132)])
    pygame.draw.ellipse(canvas, "#8FB08A", (66, 28, 68, 28))
    pygame.draw.circle(canvas, "#FFFFFF" if haunting else "#EFE8FC", (66, 74), 10)
    draw_eyes(canvas, (84, 92, 17), (122, 92, 17))

def draw_sweet_potato(canvas):
    for angle in (-40, 0, 40):
        tip = pygame.Vector2(100, 56) + pygame.Vector2(0, -34).rotate(angle)
        pygame.draw.line(canvas, "#5FA83A", (100, 58), tip, 14)
        pygame.draw.circle(canvas, "#5FA83A", tip, 8)
    pygame.draw.polygon(canvas, "#D9774A", [(78, 48), (122, 48), (156, 100), (142, 150), (110, 184), (90, 184), (58, 150), (44, 100)])
    pygame.draw.ellipse(canvas, "#D9774A", (40, 58, 120, 96))
    for start, end in (((74, 62), (96, 66)), ((112, 150), (130, 144)), ((82, 160), (100, 164))):
        pygame.draw.line(canvas, "#B55A30", start, end, 5)
    for x in (62, 138):
        pygame.draw.circle(canvas, "#FFB3B8", (x, 126), 12)
    draw_eyes(canvas, (80, 100, 18), (122, 100, 18), look=(1, 0))
    # Eyelashes
    for x, side in ((62, -1), (140, 1)):
        pygame.draw.line(canvas, BLACK, (x, 88), (x + side * 11, 80), 5)
        pygame.draw.line(canvas, BLACK, (x - side * 6, 82), (x + side * 1, 71), 5)

def draw_sap_fling(canvas):
    draw_pult_arm(canvas, "#F2A02C")
    pygame.draw.polygon(canvas, "#9A6233", [(70, 66), (144, 66), (152, 150), (170, 180), (44, 180), (62, 150)])
    pygame.draw.ellipse(canvas, "#D9A868", (68, 52, 78, 30))
    pygame.draw.ellipse(canvas, "#9A6233", (86, 59, 42, 16), 4)
    # Sap that runs down its bark
    pygame.draw.line(canvas, "#F2A02C", (138, 76), (138, 122), 12)
    pygame.draw.circle(canvas, "#F2A02C", (138, 124), 9)
    pygame.draw.line(canvas, "#7A4A24", (84, 140), (80, 172), 5)
    pygame.draw.line(canvas, "#7A4A24", (112, 144), (114, 172), 5)
    draw_eyes(canvas, (86, 106, 15), (118, 106, 15), look=(1, 0))

def draw_fire_peashooter(canvas):
    draw_stem(canvas)
    # Flames on its head
    pygame.draw.polygon(canvas, "#F7922E", [(48, 74), (18, 50), (46, 46), (44, 16), (74, 34), (94, 14), (106, 38), (130, 28), (128, 60)])
    pygame.draw.polygon(canvas, "#FFD65A", [(62, 60), (44, 44), (62, 44), (66, 32), (80, 46), (94, 32), (102, 56)])
    pygame.draw.rect(canvas, "#D8362A", (100, 62, 74, 40))
    pygame.draw.rect(canvas, "#8E1F1A", (164, 56, 14, 52), border_radius=5)
    pygame.draw.circle(canvas, "#D8362A", (94, 86), 42)
    draw_eyes(canvas, (82, 76, 15), (116, 76, 15), look=(1, 0))

def draw_hurrikale(canvas):
    pygame.draw.rect(canvas, "#BFE3C4", (84, 120, 32, 62), border_radius=8)
    # Curly leaves, which the wind blows to the right
    for tip in ((46, 128), (154, 128), (52, 86), (152, 82), (84, 54), (130, 50)):
        for i in range(6):
            pygame.draw.circle(canvas, "#2F8F7A", pygame.Vector2(22, 0).rotate(i * 60) + tip, 12)
        pygame.draw.line(canvas, "#2F8F7A", (100, 110), tip, 40)
    for tip in ((46, 128), (154, 128), (52, 86), (152, 82), (84, 54), (130, 50)):
        pygame.draw.line(canvas, "#8FD6BC", (100, 110), tip, 6)
    pygame.draw.circle(canvas, "#56B89C", (100, 112), 42)
    draw_eyes(canvas, (84, 110, 16), (118, 110, 16), look=(1, 0))

def draw_lava_guava(canvas):
    pygame.draw.ellipse(canvas, "#6FA03A", (28, 54, 144, 128))
    # Lava that boils over the top
    pygame.draw.ellipse(canvas, "#F0562A", (50, 42, 100, 40))
    for x, bottom in ((58, 96), (100, 88), (142, 104)):
        pygame.draw.line(canvas, "#F0562A", (x, 62), (x, bottom), 18)
        pygame.draw.circle(canvas, "#F0562A", (x, bottom), 9)
    pygame.draw.ellipse(canvas, "#FFC63B", (68, 48, 64, 22))
    for x, y, radius in ((76, 34, 11), (120, 26, 9)):
        pygame.draw.circle(canvas, "#FFC63B", (x, y), radius)
    draw_eyes(canvas, (80, 126, 17), (122, 126, 17))

# A shy flower that lets its head hang
def draw_shrinking_violet(canvas):
    pygame.draw.lines(canvas, LEAF, False, [(100, 176), (128, 140), (136, 96), (120, 60)], 12)
    pygame.draw.ellipse(canvas, LEAF, (52, 160, 96, 22))
    pygame.draw.ellipse(canvas, LEAF, (128, 118, 50, 24))
    for angle in (0, 72, 144, 216, 288):
        petal = pygame.Vector2(90, 88) + pygame.Vector2(0, 38).rotate(angle)
        pygame.draw.circle(canvas, "#8A5BD6", petal, 28)
    for angle in (0, 72, 144, 216, 288):
        pygame.draw.circle(canvas, "#B494F0", pygame.Vector2(90, 88) + pygame.Vector2(0, 42).rotate(angle), 11)
    pygame.draw.circle(canvas, "#F6DC7A", (90, 90), 33)
    draw_eyes(canvas, (76, 92, 14), (106, 92, 14), look=(-0.5, 1))

def draw_electric_currant(canvas):
    draw_stem(canvas)
    for x, y in ((62, 128), (138, 128), (100, 140)):
        pygame.draw.circle(canvas, "#8E1F4F", (x, y), 25)
    pygame.draw.circle(canvas, "#C42B5E", (100, 86), 46)
    pygame.draw.circle(canvas, "#EC7A9C", (72, 58), 8)
    # The sparks on its head
    for points in ([(70, 40), (52, 32), (58, 22), (34, 16)], [(100, 42), (90, 34), (110, 28), (100, 19)], [(130, 40), (148, 34), (142, 22), (166, 16)]):
        pygame.draw.lines(canvas, "#7FD4FF", False, points, 8)
    draw_eyes(canvas, (83, 86, 16), (117, 86, 16))

# "growth" goes from 0 to 2. It stands on the ground at every size.
def draw_kiwibeast(canvas, growth=0):
    size = (0.62, 0.8, 1)[growth]
    def at(x, y):
        return 100 + (x - 100) * size, 182 + (y - 182) * size
    
    for x in (72, 126):
        pygame.draw.line(canvas, "#6B7A2E", at(x, 150), at(x, 174), round(22 * size))
        pygame.draw.line(canvas, "#6B7A2E", at(x - 6, 175), at(x + 18, 175), round(14 * size))
    # Spikes along its back, more as it grows
    for i in range(3 + 2 * growth):
        angle = -12 - i * 21
        spike, side = pygame.Vector2(0, -82).rotate(angle), pygame.Vector2(13, 0).rotate(angle)
        pygame.draw.polygon(canvas, "#7DB83A", [at(*(point + (100, 98))) for point in (spike, spike * 0.7 + side, spike * 0.7 - side)])
    pygame.draw.circle(canvas, "#8A5F35", at(100, 98), 64 * size)
    # Its belly is a slice of kiwi
    pygame.draw.circle(canvas, "#9CCB3B", at(110, 124), 33 * size)
    pygame.draw.circle(canvas, "#F1F3C4", at(110, 124), 13 * size)
    for i in range(8):
        pygame.draw.circle(canvas, BLACK, at(*(pygame.Vector2(21, 0).rotate(i * 45) + (110, 124))), 3 * size)
    draw_eyes(canvas, (*at(88, 72), 17 * size), (*at(128, 72), 17 * size), look=(1, 0))

MODELS = {
    "squash": draw_squash,
    "jalapeno": draw_jalapeno,
    "hypnoshroom": draw_hypno_shroom,
    "peanut": draw_pea_nut,
    "homingthistle": draw_homing_thistle,
    "ghostpepper": draw_ghost_pepper,
    "sweetpotato": draw_sweet_potato,
    "sapfling": draw_sap_fling,
    "firepeashooter": draw_fire_peashooter,
    "hurrikale": draw_hurrikale,
    "lavaguava": draw_lava_guava,
    "shrinkingviolet": draw_shrinking_violet,
    "electriccurrant": draw_electric_currant,
    "kiwibeast": draw_kiwibeast
}

def draw_thistle_thorn(canvas):
    for i in range(8):
        tip, side = pygame.Vector2(88, 0).rotate(i * 45), pygame.Vector2(0, 24).rotate(i * 45)
        pygame.draw.polygon(canvas, "#B565D9", [tip + (100, 100), side + (100, 100), (100, 100) - side])
    pygame.draw.circle(canvas, "#DDA0F2", (100, 100), 36)

def draw_sap(canvas):
    draw_ball(canvas, "#F2A02C", "#FFD98A")

# A pea in a flame that trails behind it
def draw_fire_pea(canvas):
    pygame.draw.polygon(canvas, "#E8452A", [(120, 44), (56, 34), (72, 60), (14, 74), (50, 100), (14, 128), (72, 142), (56, 168), (120, 156)])
    pygame.draw.circle(canvas, "#E8452A", (128, 100), 56)
    pygame.draw.circle(canvas, "#FFC63B", (130, 100), 40)

SHOTS = {
    "homingthistle": (draw_thistle_thorn, 0.24, True),
    "sapfling": (draw_sap, 0.24, False),
    "firepeashooter": (draw_fire_pea, 0.27, False)
}

def draw_sap_puddle(canvas):
    for box in ((16, 74, 128, 74), (70, 56, 112, 82), (54, 104, 116, 64)):
        pygame.draw.ellipse(canvas, "#D98A1F", box)
    for box in ((36, 88, 56, 22), (112, 76, 40, 18), (96, 126, 48, 18)):
        pygame.draw.ellipse(canvas, "#F9C467", box)

def draw_lava(canvas):
    pygame.draw.rect(canvas, "#6B2A1E", (16, 22, 168, 158), border_radius=44)
    pygame.draw.rect(canvas, "#F0562A", (28, 34, 144, 134), border_radius=36)
    for x, y, radius in ((66, 74, 20), (124, 62, 13), (134, 116, 23), (76, 136, 14)):
        pygame.draw.circle(canvas, "#FFC63B", (x, y), radius)

GROUND = {
    "sapfling": draw_sap_puddle,
    "lavaguava": draw_lava
}
