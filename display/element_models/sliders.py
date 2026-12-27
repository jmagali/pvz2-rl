import pygame

ABOUT = "Sliders send zombies to the next row."

# A block of ice in the water, with a frozen hand that points the way
def slider(up):
    def draw(canvas):
        canvas.fill("#4C9CC4")
        pygame.draw.rect(canvas, "#2C6E92", (12, 12, 176, 176), border_radius=30)
        pygame.draw.rect(canvas, "#BFE6F7", (18, 18, 164, 164), border_radius=26)
        pygame.draw.rect(canvas, "#E6F7FF", (30, 30, 140, 140), 7, border_radius=20)
        hand = pygame.Surface((200, 200), pygame.SRCALPHA)
        pygame.draw.rect(hand, "#6E9A6A", (70, 96, 62, 52), border_radius=14)
        pygame.draw.rect(hand, "#6E9A6A", (74, 42, 20, 70), border_radius=10)
        for x in (96, 114):
            pygame.draw.rect(hand, "#5B8558", (x, 92, 16, 34), border_radius=8)
        pygame.draw.rect(hand, "#7A5C3C", (74, 142, 54, 22))
        canvas.blit(hand if up else pygame.transform.flip(hand, False, True), (0, 0))
    return draw

TILES = {"up": slider(True), "down": slider(False)}
