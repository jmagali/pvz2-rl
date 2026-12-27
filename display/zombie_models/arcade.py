"""Arcade Zombie: a player with a joystick on his jumper, who pushes a machine."""
from display.zombie_models.shared import BLACK, circle, dressed, ellipse, eyes, line, rect

def jumper(canvas, look):
    line(canvas, BLACK, (98, 128), (98, 104), 5)
    circle(canvas, "#D8362A", (98, 102), 9)
    rect(canvas, BLACK, (82, 126, 32, 9), 3)

def cap(canvas, look):
    ellipse(canvas, "#7BE04A", (62, 12, 72, 42))
    rect(canvas, "#7BE04A", (96, 32, 60, 11), 5)
    eyes(canvas)

def draw(canvas, look):
    dressed(canvas, look, suit="#F5E663", trousers="#3E6FC4", dress=jumper, hat=cap)
