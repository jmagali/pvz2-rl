"""The zombies from the front yard: brown suits, white shirts and red ties."""
from display.zombie_models.shared import polygon

SUIT, TROUSERS = "#6B4A35", "#3E4A66"

def dress(canvas, look):
    polygon(canvas, "#F0EAD8", (82, 84), (114, 84), (98, 116))
    polygon(canvas, "#C4413A", (92, 86), (104, 86), (101, 94), (106, 122), (98, 130), (90, 122), (95, 94))

# A few last hairs
def hat(canvas, look):
    for x in (92, 100, 108):
        polygon(canvas, "#4A3A2C", (x - 2, 26), (x + 2, 26), (x + 8, 12))
