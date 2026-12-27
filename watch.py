"""The window of ppo.py --watch. It shows every game the model practises in, while it trains.

It only looks at the games and never changes them, so the training stays exactly the same.
ppo.py calls it after every tick, and between the parts of the work that take long.
"""
import math
import os
import time
# Runs that train side by side only report their own progress in the terminal
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
import pygame
import renderer
from game import CHOOSING, LOST, PLAYING, SEED_SLOTS, WON
from pieces import MOWER_WIDTH, TICK_SECONDS, TICKS_PER_SECOND
from train import TICKS_PER_STEP

# The window starts with this size, or smaller if the screen is smaller
WINDOW_SIZE = (1500, 900)
# Most frames drawn per second of real time
WATCH_FPS = 60
# How long clicks and the text at the top may wait while the lawns are not being drawn, in seconds
CHECK_SECONDS = 0.1
# Ticks between two frames. Drawing less often leaves more time for training.
DRAW_EVERY = (1, 5, 20, 80)
FIRST_DRAW_EVERY = 1        # Position in that list

# Space in pixels: the bars at the top and bottom, between the lawns, and for the text under each lawn
HEADER = 64
FOOTER = 28
GAP = 8
CAPTION = 16
# How much of a cell the lawn mowers get, to the left of a small lawn
MOWER_CELLS = 0.6
# Cells smaller than this are drawn twice as big and then shrunk, which keeps their details sharp
SMALL_CELL = 50

# How long the end of a game stays visible before its next one is shown, in seconds of real time
RESULT_SECONDS = 1.2
RESULTS = {WON: ("WON", pygame.Color("#5BD75B")), LOST: ("LOST", pygame.Color("#E5281E"))}
# For games that took too long
CUT_OFF = ("OUT OF TIME", pygame.Color("#F2B134"))

BACKGROUND = pygame.Color("#2B1B0D")

# Draws everything on one lawn. "lawn" is the empty lawn. These are the same layers as in human_renderer
# in renderer.py, except for the lawn mowers, which have a fixed size there.
def draw_game(canvas, game, size, lawn):
    canvas.blit(lawn, (0, 0))
    renderer.draw_projectiles(canvas, game, size, 1, leaving=True)
    renderer.draw_plants(canvas, game, size)
    renderer.draw_projectiles(canvas, game, size, 1, leaving=False)
    mower_model = renderer.make_model(renderer.draw_mower, round(size * MOWER_WIDTH))
    for mower in game.mowers:
        if mower is not None:
            centre = (renderer.LAWN_LEFT + round((mower.x + MOWER_WIDTH / 2) * size), round((mower.row + 0.6) * size))
            canvas.blit(mower_model, mower_model.get_rect(center=centre))
    renderer.draw_zombies(canvas, game, size, 1)
    renderer.draw_effects(canvas, game, size)
    if game.status == PLAYING:
        renderer.draw_suns(canvas, game, size, 1)
    elif game.status == CHOOSING:
        # The plants it has chosen so far
        for i, plant in enumerate(game.chosen):
            x = renderer.LAWN_LEFT + round((game.cols - game.slots + 2 * i) / 2 * size)
            canvas.blit(renderer.plant_model(game.plant_names[plant], size), (x, game.rows // 2 * size))

class TrainingWindow:
    """Shows the games of one training run. "games" is the Games object of ppo.py."""
    def __init__(self, name, games, round_steps):
        self.name = name
        self.games = games
        self.round_ticks = round_steps * TICKS_PER_STEP
        self.rows, self.cols = games.envs[0].rows, games.envs[0].cols
        self.open = True
        self.drawing = True
        self.draw_every = FIRST_DRAW_EVERY
        # Number of the game that is shown big, or None
        self.big = None
        
        # What the last round looked like, for the header
        self.round, self.rounds, self.steps, self.last_step, self.entropy = 0, 0, 0, 0, None
        # What it is busy with while the games stand still, as (text, share done), or None
        self.busy_with = None
        self.ticks = 0
        self.next_frame = 0.0       # The earliest moment for another frame
        self.next_check = 0.0       # When to look for clicks at the latest
        self.speed = None
        self.measured = (0.0, 0)    # When the speed was last measured, and the ticks at that moment
        
        self.shown = [env.game for env in games.envs]
        # The games that just ended, as {number: (game, when it ended)}
        self.ended = {}
        
        pygame.display.init()
        pygame.font.init()
        # Leaves some space for the taskbar and the title of the window
        screen_width, screen_height = pygame.display.get_desktop_sizes()[0]
        size = (min(WINDOW_SIZE[0], screen_width - 20), min(WINDOW_SIZE[1], screen_height - 100))
        self.screen = pygame.display.set_mode(size, pygame.RESIZABLE)
        pygame.display.set_caption(f"{name} is training")
        self.plan_layout()
        self.draw()
    
    # ---- What ppo.py calls ----
    
    def start_round(self, number, rounds, steps, last_step, entropy):
        self.round, self.rounds, self.steps, self.last_step, self.entropy = number, rounds, steps, last_step, entropy
        self.busy_with = None
        self.ticks = 0
        self.measured = (time.perf_counter(), 0)
    
    # After every tick of all games
    def tick(self):
        if not self.open:
            return
        self.ticks += 1
        # Minimizing the window saves the drawing too
        lawns = self.ticks % DRAW_EVERY[self.draw_every] == 0 and self.drawing and pygame.display.get_active()
        if lawns:
            # Waits if the previous frame was only just drawn, which happens with few games or a single big one
            time.sleep(max(self.next_frame - time.perf_counter(), 0))
        elif time.perf_counter() < self.next_check:
            return
        
        now = time.perf_counter()
        before, ticks = self.measured
        if now - before > 1:
            self.speed = (self.ticks - ticks) / TICKS_PER_STEP * len(self.games.envs) / (now - before)
            self.measured = (now, self.ticks)
        
        self.draw(self.handle_events() or lawns)
    
    # While it learns or is tested. The games stand still then, but the window has to keep reacting.
    def busy(self, text, done, total):
        if not self.open or (self.busy_with and time.perf_counter() < self.next_check):
            return
        started = self.busy_with is None
        self.busy_with = (text, done / total)
        self.draw(self.handle_events() or started)
    
    def close(self):
        if self.open:
            self.open = False
            pygame.quit()
    
    # ---- Clicks and keys ----
    
    # Returns whether the lawns have to be drawn again
    def handle_events(self):
        changed = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print(f"{self.name}: the window is closed, but the training goes on. Press Ctrl+C to stop and save.", flush=True)
                self.close()
                return False
            if event.type == pygame.VIDEORESIZE:
                self.screen = pygame.display.get_surface()
                self.plan_layout()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.big = self.game_at(event.pos) if self.big is None else None
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.big = None
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                self.drawing = not self.drawing
            elif event.type == pygame.KEYDOWN and event.key in (pygame.K_UP, pygame.K_DOWN):
                change = 1 if event.key == pygame.K_DOWN else -1
                self.draw_every = min(max(self.draw_every + change, 0), len(DRAW_EVERY) - 1)
            else:
                # The window may have been covered or minimized
                changed = changed or event.type == pygame.WINDOWEXPOSED
                continue
            changed = True
        return changed
    
    # ---- Where everything goes ----
    
    # Picks the number of columns that gives the biggest lawns
    def plan_layout(self):
        width, height = self.screen.get_size()
        # Drawings are kept for every size, and the old sizes are not needed anymore
        renderer.make_model.cache_clear()
        
        number = len(self.games.envs)
        self.cell, self.columns = 0, 1
        for columns in range(1, number + 1):
            wide = (width - GAP) / columns - GAP
            high = (height - HEADER - FOOTER - GAP) / math.ceil(number / columns) - GAP - CAPTION
            cell = int(min(wide / (self.cols + MOWER_CELLS), high / self.rows))
            if cell > self.cell:
                self.cell, self.columns = cell, columns
        # A tiny window can't show everything, but should not break either
        self.cell = max(self.cell, 4)
        self.scale = 2 if self.cell < SMALL_CELL else 1
        self.canvas, self.lawn = self.make_canvas(self.cell * self.scale)
        
        self.big_cell = max(min((width - renderer.LAWN_LEFT) // self.cols, (height - HEADER - FOOTER - CAPTION - GAP) // self.rows), 4)
        self.big_canvas, self.big_lawn = self.make_canvas(self.big_cell)
    
    # A surface to draw a game on, and the empty lawn. The functions in renderer.py leave space for the bar on the left.
    def make_canvas(self, size):
        # At least high enough for the seed packets
        height = max(self.rows * size, renderer.seed_packet(SEED_SLOTS).top)
        canvas = pygame.Surface((renderer.LAWN_LEFT + self.cols * size, height)).convert()
        canvas.fill(BACKGROUND)
        renderer.draw_lawn(canvas, self.rows, self.cols, size)
        return canvas, canvas.copy()
    
    # The box of a small lawn, without the text under it
    def lawn_box(self, number):
        rows = math.ceil(len(self.games.envs) / self.columns)
        width, height = round(self.cell * (self.cols + MOWER_CELLS)), self.cell * self.rows
        row, column = divmod(number, self.columns)
        # The space that is left over goes around the lawns
        left = (self.screen.get_width() - self.columns * (width + GAP) + GAP) // 2
        top = HEADER + (self.screen.get_height() - HEADER - FOOTER - rows * (height + CAPTION + GAP) + GAP) // 2
        return pygame.Rect(left + column * (width + GAP), top + row * (height + CAPTION + GAP), width, height)
    
    # The number of the game at this position, or None
    def game_at(self, position):
        for number in range(len(self.games.envs)):
            box = self.lawn_box(number)
            if box.union(box.move(0, CAPTION)).collidepoint(position):
                return number
        return None
    
    # ---- Drawing ----
    
    # Without "lawns", only the text at the top is updated
    def draw(self, lawns=True):
        if not self.open:
            return
        if lawns:
            self.screen.fill(BACKGROUND)
            self.find_ended()
            if self.big is None:
                for number in range(len(self.games.envs)):
                    self.draw_small(number)
            else:
                self.draw_big(self.big)
            if self.busy_with or not self.drawing:
                # Darker while nothing moves
                shade = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
                shade.fill((0, 0, 0, 120))
                self.screen.blit(shade, (0, 0))
            self.draw_footer()
        self.draw_header()
        pygame.display.flip()
        now = time.perf_counter()
        self.next_frame, self.next_check = now + 1 / WATCH_FPS, now + CHECK_SECONDS
    
    # Games start again as soon as they end, so remember the old ones to show how they ended
    def find_ended(self):
        now = time.perf_counter()
        for number, env in enumerate(self.games.envs):
            if env.game is not self.shown[number]:
                self.ended[number] = (self.shown[number], now)
                self.shown[number] = env.game
        self.ended = {number: (game, since) for number, (game, since) in self.ended.items() if now - since < RESULT_SECONDS}
    
    # The game to show in this place, and its result if it has just ended
    def look_at(self, number):
        if number in self.ended:
            game = self.ended[number][0]
            return game, RESULTS.get(game.status, CUT_OFF)
        return self.shown[number], None
    
    def draw_small(self, number):
        game, result = self.look_at(number)
        box = self.lawn_box(number)
        draw_game(self.canvas, game, self.cell * self.scale, self.lawn)
        strip = box.width - self.cell * self.cols
        part = self.canvas.subsurface((renderer.LAWN_LEFT - strip * self.scale, 0, box.width * self.scale, box.height * self.scale))
        if self.scale == 1:
            self.screen.blit(part, box)
        else:
            self.screen.blit(pygame.transform.smoothscale(part, box.size), box)
        self.draw_result(box, result, max(self.cell * 2, 18))
        
        y = box.bottom + CAPTION // 2 + 1
        size = 17 if box.width > 170 else 14
        renderer.draw_sun_at(self.screen, (box.left + 6, y), 14)
        renderer.draw_text(self.screen, str(game.sun), size, renderer.SUN_COLOUR, midleft=(box.left + 16, y))
        renderer.draw_text(self.screen, renderer.format_time(game.seconds), size, renderer.TEXT_LIGHT, center=(box.centerx, y))
        renderer.draw_text(self.screen, f"{zombies_left(game)} left", size, renderer.TEXT_LIGHT, midright=(box.right, y))
    
    def draw_big(self, number):
        game, result = self.look_at(number)
        draw_game(self.big_canvas, game, self.big_cell, self.big_lawn)
        pygame.draw.rect(self.big_canvas, renderer.SIDEBAR_COLOUR, (0, 0, renderer.SIDEBAR_WIDTH, self.big_canvas.get_height()))
        renderer.draw_sun_at(self.big_canvas, renderer.SUN_COUNTER, 52)
        renderer.draw_text(self.big_canvas, str(game.sun), 38, renderer.TEXT_LIGHT, midleft=(70, renderer.SUN_COUNTER[1]))
        renderer.draw_seed_packets(self.big_canvas, game, None)
        
        middle = self.screen.get_rect().centerx
        box = self.big_canvas.get_rect(midtop=(middle, HEADER))
        self.screen.blit(self.big_canvas, box)
        self.draw_result(pygame.Rect(box.left + renderer.SIDEBAR_WIDTH, box.top, box.width - renderer.SIDEBAR_WIDTH, self.big_cell * self.rows), result, 110)
        renderer.draw_text(self.screen, f"Game {number + 1}   time {renderer.format_time(game.seconds)}   zombies left {zombies_left(game)}", 24,
                           renderer.TEXT_LIGHT, center=(middle, box.top + self.big_cell * self.rows + CAPTION // 2 + 4))
    
    # Colours the lawn of a game that has just ended
    def draw_result(self, box, result, text_size):
        if result is None:
            return
        text, colour = result
        shade = pygame.Surface(box.size, pygame.SRCALPHA)
        shade.fill((colour.r, colour.g, colour.b, 90))
        self.screen.blit(shade, box)
        pygame.draw.rect(self.screen, colour, box.inflate(6, 6), 3)
        for offset, text_colour in ((2, renderer.BLACK), (0, renderer.WHITE)):
            renderer.draw_text(self.screen, text, text_size, text_colour, center=(box.centerx + offset, box.centery + offset))
    
    def draw_header(self):
        width = self.screen.get_width()
        pygame.draw.rect(self.screen, renderer.SIDEBAR_COLOUR, (0, 0, width, HEADER - GAP))
        renderer.draw_text(self.screen, self.name, 38, renderer.SUN_COLOUR, midleft=(14, 28))
        
        finished = self.games.finished
        steps = self.steps + self.ticks // TICKS_PER_STEP * len(self.games.envs)
        facts = (
            ("round", f"{self.round} of {self.rounds}" if self.rounds else "-"),
            ("steps", f"{steps:,} of {self.last_step:,}" if self.rounds else "-"),
            (f"won of last {len(finished) or 100}", f"{sum(won for _, won, _ in finished) / len(finished):.0%}" if finished else "-"),
            ("entropy", "-" if self.entropy is None else f"{self.entropy:.2f}"),
            ("steps/s in play", "-" if self.speed is None else f"{self.speed:,.0f}"),
            ("real time", "-" if self.speed is None else f"{self.speed / len(self.games.envs) * TICKS_PER_STEP / TICKS_PER_SECOND:,.0f}x")
        )
        # Narrow windows leave out the last ones
        x = 150
        for (label, value), space in zip(facts, (90, 190, 120, 75, 120, 120)):
            if x + space > width - 270:
                break
            renderer.draw_text(self.screen, value, 26, renderer.TEXT_LIGHT, midleft=(x, 20))
            renderer.draw_text(self.screen, label, 18, renderer.CARD_COLOUR, midleft=(x, 41))
            x += space
        
        # What it is doing, and how far it is
        if self.busy_with:
            text, share = self.busy_with
        else:
            text = "Playing" if self.drawing else "Playing, not drawn"
            share = self.ticks / self.round_ticks
        renderer.draw_text(self.screen, text, 24, renderer.SUN_COLOUR if self.busy_with else renderer.TEXT_LIGHT, midleft=(width - 254, 20))
        bar = pygame.Rect(width - 254, 35, 240, 10)
        pygame.draw.rect(self.screen, renderer.SLOT_COLOUR, bar)
        pygame.draw.rect(self.screen, renderer.SUN_COLOUR, (*bar.topleft, round(bar.width * min(share, 1)), bar.height))
    
    def draw_footer(self):
        width, height = self.screen.get_size()
        pygame.draw.rect(self.screen, renderer.SIDEBAR_COLOUR, (0, height - FOOTER + 4, width, FOOTER))
        seconds = DRAW_EVERY[self.draw_every] * TICK_SECONDS
        parts = [
            "Click a lawn: show it big" if self.big is None else "Click or Esc: show all",
            "Space: stop drawing, to train faster" if self.drawing else "Space: draw again",
            f"Up / Down: draw more or less often (now every {seconds:g} s of game time)",
            "Training goes on if you close this window"
        ]
        # Narrow windows leave out the last ones
        while len(parts) > 1 and renderer.get_font(20).size((" " * 6).join(parts))[0] > width - 2 * GAP:
            parts.pop()
        renderer.draw_text(self.screen, (" " * 6).join(parts), 20, renderer.TEXT_LIGHT, center=(width // 2, height - FOOTER // 2 + 2))

def zombies_left(game):
    return len(game.spawns) - game.next_spawn + len(game.zombies)
