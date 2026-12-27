from display.element_models.shared import draw_storm

MESSAGE = "Snowstorm!"
ABOUT = "Snowstorms carry zombies past the first plants."

def draw_over(screen, game, size, progress, left):
    draw_storm(screen, game, size, progress, left, ("#E8F4FC", "#BCDCF0", "#FFFFFF"))
