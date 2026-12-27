"""Drawings of the plants from Big Wave Beach."""
import pygame
from display.plant_models.shared import draw_eyes

# Flat and low, because other plants stand on it. They would hide half of its eyes, so it has none then.
def draw_lily_pad(canvas, covered=0):
    pygame.draw.ellipse(canvas, "#3E8E3A", (10, 126, 180, 62))
    pygame.draw.ellipse(canvas, "#62B548", (18, 128, 164, 50))
    for tip in ((34, 146), (62, 134), (138, 134), (28, 164)):
        pygame.draw.line(canvas, "#8ED06A", (100, 156), tip, 4)
    # The cut that lily pads have on one side
    pygame.draw.polygon(canvas, (0, 0, 0, 0), [(120, 150), (200, 126), (200, 152)])
    if not covered:
        draw_eyes(canvas, (80, 156, 13), (114, 156, 13))

# A bunch of seaweed that floats low in the water, with loose ends
def draw_tangle_kelp(canvas):
    for points in (
        [(66, 150), (40, 120), (50, 86), (30, 58)], [(88, 140), (78, 96), (92, 66), (78, 30)],
        [(114, 140), (126, 98), (110, 64), (128, 36)], [(136, 150), (162, 122), (150, 90), (172, 66)]
    ):
        for start, end in zip(points, points[1:]):
            pygame.draw.line(canvas, "#2F7A3C", start, end, 17)
        for point in points:
            pygame.draw.circle(canvas, "#2F7A3C", point, 9)
    pygame.draw.ellipse(canvas, "#3F9A4A", (38, 92, 124, 88))
    draw_eyes(canvas, (82, 126, 17), (120, 126, 17))

MODELS = {
    "lilypad": draw_lily_pad,
    "tanglekelp": draw_tangle_kelp
}
