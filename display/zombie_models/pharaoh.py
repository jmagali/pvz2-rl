"""Pharaoh Zombie: walks in a golden sarcophagus, and wears a golden mask underneath."""
from display.zombie_models.shared import GOLD, dressed, eyes, line, polygon, rect

STRIPES = "#2F6FB0"

def headcloth(canvas, look):
    polygon(canvas, GOLD, (56, 88), (66, 30), (98, 16), (130, 30), (142, 88), (122, 84), (120, 42), (76, 40), (72, 84))
    for y in (50, 64, 78):
        line(canvas, STRIPES, (62, y), (70, y - 2), 5)
        line(canvas, STRIPES, (128, y - 2), (138, y), 5)

def draw(canvas, look):
    if look.state:
        dressed(canvas, look, hat=headcloth)
        return
    lean = round(4 * look.swing)
    polygon(canvas, GOLD, (64, 184), (46, 76), (62, 18 + lean), (98, 4 + lean), (134, 18 + lean), (150, 76), (132, 184))
    polygon(canvas, "#C98F1E", (74, 176), (60, 92), (136, 92), (122, 176))
    for y in (104, 124, 144, 164):
        line(canvas, STRIPES, (68, y), (128, y), 7)
    rect(canvas, STRIPES, (60, 28 + lean, 76, 12), 5)
    eyes(canvas, 58 + lean)
    polygon(canvas, STRIPES, (90, 80 + lean), (106, 80 + lean), (98, 104 + lean))
