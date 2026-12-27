"""Super-Fan Imp: a small fan with a foam finger, who explodes."""
from display.zombie_models.shared import circle, imp, line, polygon, rect, small

def face(canvas, look):
    rect(canvas, "#C4413A", (64, 26, 68, 13), 5)
    for x in (72, 90, 108):
        polygon(canvas, "#C4413A", (x, 28), (x + 15, 28), (x + 4, 4))

def bombs(canvas, look):
    rect(canvas, "#F4F7FA", (72, 96, 56, 12))
    circle(canvas, "#2E343A", (98, 126), 15)
    circle(canvas, "#FFB21F" if look.pose % 4 < 2 else "#FFF2A8", (110, 112), 6)

def draw(canvas, look):
    def finger(whole, look):
        rect(whole, "#3E7FC4", (12, 66, 40, 48), 12)
        line(whole, "#3E7FC4", (28, 74), (28, 34), 16)
    imp(canvas, look, suit="#C4413A", dress=bombs, hat=face)
    small(canvas, finger, look)
