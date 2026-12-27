from display.element_models.shared import draw_storm

MESSAGE = "Sandstorm!"
ABOUT = "Sandstorms carry zombies past the first plants."

def draw_over(screen, game, size, progress, left):
    draw_storm(screen, game, size, progress, left, ("#D9B56A", "#C79D4E", "#E8CB8A"))
