import pygame

ABOUT = "Planks: only those rows can be walked on. The water swallows zombies."

def draw_sea(canvas):
    canvas.fill("#2F86B5")
    for i, y in enumerate((30, 78, 126, 174)):
        for x in range(-40 + i % 2 * 50, 200, 100):
            pygame.draw.arc(canvas, "#7FC4E4", (x, y - 14, 60, 28), 0.3, 2.8, 5)

# The water shows above and below it
def draw_plank(canvas):
    draw_sea(canvas)
    pygame.draw.rect(canvas, "#3B2412", (0, 24, 200, 160))
    for i in range(3):
        pygame.draw.rect(canvas, ("#A9743F", "#B98350", "#A06B39")[i], (0, 28 + i * 50, 200, 46))
        for x in (12, 188):
            pygame.draw.circle(canvas, "#5B3A1F", (x, 51 + i * 50), 5)

TILES = {"sea": draw_sea, "plank": draw_plank}
