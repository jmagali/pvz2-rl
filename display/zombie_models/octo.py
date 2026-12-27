"""Octo Zombie: a big octopus on his head, and more to throw."""
from display.zombie_models.shared import circle, draw_eyes, dressed, ellipse, eyes, line, nothing, thrown

ARMS = "#D9689A"

def octopus_on_head(canvas, look):
    circle(canvas, ARMS, (98, 24), 27)
    for x, end in ((68, 60), (84, 46), (114, 46), (130, 64)):
        line(canvas, ARMS, (x + (98 - x) * 0.3, 34), (x - (98 - x) * 0.3, end), 12)
    draw_eyes(canvas, (90, 18, 6), (106, 18, 6), look=(-1, 0))

def draw(canvas, look):
    dressed(canvas, look._replace(variant=0), hat=nothing, on_head=octopus_on_head)
    eyes(canvas)

# On a plant, with its arms around it. It looks worse the less health it has.
def octopus(canvas, cracks=0):
    colour = "#D9689A" if cracks < 2 else "#C25585" if cracks < 4 else "#A34470"
    for side in (-1, 1):
        for x, y, width in ((62, 166, 17), (46, 128, 16), (26, 170, 16)):
            line(canvas, colour, (100, 78), (100 + side * x, y - 40), width)
            line(canvas, colour, (100 + side * x, y - 40), (100 + side * (x - 14), y), width)
    ellipse(canvas, colour, (56, 26, 88, 84))
    draw_eyes(canvas, (84, 74, 11), (116, 74, 11))

BLOCKS = {"octopus": octopus}
EFFECTS = {"octopus_throw": thrown(octopus, 0.6, 0.6)}
