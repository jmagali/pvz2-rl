"""The window that shows a game. It draws, reacts to clicks and keys, and decides how fast game time passes."""
import pygame
from display import renderer
from display.element_models import ELEMENT_MODELS
from display.controls import Controls
from simulation.challenges import CHALLENGES
from simulation.game import CHOOSING, PLAYING
from simulation.pieces import AMBUSH_WARNING, TICKS_PER_SECOND, sun_pieces, to_ticks
from simulation.environment import TICKS_PER_STEP

# Most frames the window draws per second of real time
WINDOW_FPS = 60

# How long before a wave with a flag the window warns for it, in seconds of game time
WARNING_SECONDS = 4

class Window:
    # "player_name" says which model is playing, and is only shown
    def __init__(self, env, size=128, player_name="the AI"):
        self.env = env
        self.player_name = player_name
        # Pixels per cell
        self.size = size
        
        pygame.init()
        self.screen = pygame.display.set_mode(renderer.window_size(env.rows, env.cols, size))
        # Only slows the window down for watching. Game time is counted by the game itself.
        self.clock = pygame.time.Clock()
        self.controls = Controls()
        # How far the window has moved from the previous tick (0) to the latest one (1)
        self.tick_progress = 0.0
        self.new_game()
    
    @property
    def playing_now(self):
        return "You" if self.controls.playing else self.player_name
    
    def new_game(self):
        self.env.reset()
        pygame.display.set_caption(f"Plants vs. Zombies 2: {self.playing_now}")
        # Whoever plays only changes together with a new game
        self.env.game.auto_collect = not self.controls.playing
        # When the AI last removed a plant from each cell, so the window can point it out
        self.removed = {}
        # The suns that plants and zombies just gave the AI, to show them popping out
        self.popped = []
        # The latest message about a wave, and when it appeared
        self.message = None
        # Whether it was already announced what kind of special level this is
        self.introduced = False
        # Real time spent watching this level, to compare with the game time. Stops when the level is over.
        self.real_seconds = 0.0
        self.clock.tick()
    
    # Plays one step of the environment, and draws the game after every tick instead of only at the end
    def play_step(self, action):
        plants_before = [list(row) for row in self.env.game.grid]
        self.env.start_step(action)
        for row, plants in enumerate(plants_before):
            for col, plant in enumerate(plants):
                if plant is not None and self.env.game.grid[row][col] is None:
                    self.removed[row, col] = pygame.time.get_ticks()
        
        for _ in range(TICKS_PER_STEP):
            self.env.game.tick()
            self.note_suns()
            self.note_waves()
            if self.animate_tick():
                # The rest of this step belonged to the previous game
                self.new_game()
                return
        self.env.finish_step()
    
    # Remembers when the AI got sun. A person's suns are pieces in the game already.
    def note_suns(self):
        game, now = self.env.game, pygame.time.get_ticks()
        self.popped = [sun for sun in self.popped if now - sun[-1] < 3000]
        if game.status == PLAYING:
            for amount, x, y in game.new_suns:
                self.popped += [(x, y, i, piece, now) for i, piece in enumerate(sun_pieces(amount))]
    
    # Picks the message for this moment, if there is one. In a level without waves there is nothing to announce.
    def note_waves(self):
        game, waves = self.env.game, self.env.game.level.get("waves")
        if not self.introduced and game.status != CHOOSING:
            self.introduced = True
            kind = next((name for name in CHALLENGES if name in game.level), None)
            if kind and self.controls.speed < renderer.MESSAGE_SPEED_LIMIT:
                self.message = (ELEMENT_MODELS[kind].NAME, pygame.time.get_ticks())
        if not waves or game.status != PLAYING or self.controls.speed >= renderer.MESSAGE_SPEED_LIMIT:
            return
        if game.ticks == to_ticks(waves[-1]["time"]):
            self.message = ("Final wave!", pygame.time.get_ticks())
        elif any(game.ticks == to_ticks(ambush["time"] - AMBUSH_WARNING) for ambush in game.level.get("ambushes", ())) and game.ambush:
            name = "Necromancy!" if game.ambush == "necromancy" else getattr(ELEMENT_MODELS.get(game.ambush), "MESSAGE", None)
            self.message = (name, pygame.time.get_ticks()) if name else self.message
        elif any(wave["flag"] and game.ticks == to_ticks(wave["time"] - WARNING_SECONDS) for wave in waves):
            self.message = ("A huge wave of zombies is approaching!", pygame.time.get_ticks())
    
    # Draws the in-between frames that lead up to the latest tick. Returns True when a new game should start.
    def animate_tick(self):
        while self.tick_progress < 1:
            renderer.human_renderer(self.screen, self.env.game, self.size, self.controls, self.removed, self.real_seconds, self.tick_progress, self.popped, self.message, self.playing_now)
            milliseconds = self.clock.tick(WINDOW_FPS)
            if self.env.game.status == PLAYING:
                self.real_seconds += milliseconds / 1000
            # Limited to 100 ms, so the game doesn't jump ahead after a pause
            self.tick_progress += min(milliseconds, 100) / 1000 * TICKS_PER_SECOND * self.controls.speed
            if self.handle_events():
                self.tick_progress = 0.0
                return True
        # Time left over counts towards the next tick, which keeps the speed accurate
        self.tick_progress -= 1
        return False
    
    # Returns True when a new game should start
    def handle_events(self):
        restart = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            restart = self.controls.handle(event, self.screen, self.env.game, self.size) or restart
        # Sun can also fall onto a mouse that isn't moving
        if pygame.mouse.get_focused():
            self.controls.hover(pygame.mouse.get_pos(), self.env.game, self.size)
        return restart
