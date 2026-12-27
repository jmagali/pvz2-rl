import pygame
from display import renderer
from simulation.game import CHOOSING, LOST, PLANNING, PLAYING, WON

# What the person at the window has chosen. None of this is seen by the AI.
class Controls:
    def __init__(self):
        # How fast the window plays: one of renderer.SPEEDS, where 1 is normal speed. Does not change the game itself.
        self.speed = 1
        # True when a person plays instead of the AI
        self.playing = False
        # The plant number that was picked up, renderer.SHOVEL, renderer.FOOD, renderer.CART, renderer.AIM, or None
        self.selected = None
        # Which column the minecart that was picked up is in
        self.cart_column = None
        # Where the plant stands that is being aimed, as (row, column)
        self.aiming = None

    # Reacts to a key or a click. Returns True when a new game should start.
    def handle(self, event, screen, game, size):
        if event.type == pygame.KEYDOWN:
            if event.unicode in [str(i + 1) for i in range(len(renderer.SPEEDS))]:
                self.speed = renderer.SPEEDS[int(event.unicode) - 1]
            elif event.key == pygame.K_p:
                return self.switch_player()
            elif event.key == pygame.K_r:
                self.selected = None
                return True
            elif event.key == pygame.K_f:
                self.select_food(game)
            elif event.key == pygame.K_ESCAPE:
                self.selected = None
        elif event.type == pygame.MOUSEMOTION:
            self.hover(event.pos, game, size)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                return self.click(event.pos, screen, game, size)
            elif event.button == 3:
                self.selected = None
        return False

    # Picks up the sun under the mouse
    def hover(self, position, game, size):
        sun = renderer.sun_at(game, size, position)
        if self.playing and sun is not None:
            game.collect(sun)

    def switch_player(self):
        self.playing = not self.playing
        self.selected = None
        return True

    def click(self, position, screen, game, size):
        speed = renderer.speed_at(screen, position)
        if speed is not None:
            self.speed = speed
            return False
        if renderer.player_button(screen).collidepoint(position):
            return self.switch_player()

        cell = renderer.cell_at(game, size, position)
        if game.status in (WON, LOST):
            self.selected = None
            return cell is not None
        if not self.playing:
            return False
        if game.status == CHOOSING:
            self.choose(position, screen, game)
            return False

        if game.status == PLANNING and renderer.zombies_button(game, size).collidepoint(position):
            game.send_zombies()
            return False
        row = renderer.mower_at(game, size, position)
        if row is not None:
            game.release_mower(row)
        elif cell is not None:
            self.use_selected(game, *cell)
        elif renderer.food_box(game, size).collidepoint(position):
            self.select_food(game)
        elif renderer.shovel_button(screen).collidepoint(position):
            self.select(renderer.SHOVEL)
        else:
            plant_type = renderer.seed_packet_at(game, position)
            if plant_type is not None and game.is_ready(plant_type):
                self.select(plant_type)
        return False

    # Clicking a chosen plant again puts it back
    def choose(self, position, screen, game):
        if renderer.start_button(screen).collidepoint(position):
            game.start()
            return
        plant_type = renderer.choice_at(screen, game, position)
        if plant_type is None:
            plant_type = renderer.seed_packet_at(game, position)
        if plant_type is not None:
            game.choose(plant_type)

    # Clicking the same thing again puts it back
    def select(self, choice):
        self.selected = None if self.selected == choice else choice

    # Picks up plant food, if there is any
    def select_food(self, game):
        if self.playing and game.status == PLAYING and game.plant_food:
            self.select(renderer.FOOD)

    # Follows the same rules as the AI. The choice is kept when the move isn't allowed.
    def use_selected(self, game, row, col):
        if self.selected is None:
            # An empty hand fires plants such as Coconut Cannon, or first aims them, and picks up a minecart
            if game.can_fire(row, col) and game.plant_types[game.grid[row][col].type]["aimed"]:
                self.selected, self.aiming = renderer.AIM, (row, col)
            elif not game.fire(row, col) and game.tile_kind(row, col) == "cart":
                self.selected = renderer.CART
                self.cart_column = col
            return
        elif self.selected == renderer.CART:
            # Clicking anywhere in its column is close enough
            done = game.move_cart(row, self.cart_column) or game.tile_kind(row, col) == "cart"
        elif self.selected == renderer.AIM:
            # The plant can be gone by now
            game.fire(*self.aiming, target=(row, col))
            done = True
        elif self.selected == renderer.SHOVEL:
            done = game.remove(row, col)
        elif self.selected == renderer.FOOD:
            done = game.feed(row, col)
        else:
            done = game.place(row, col, self.selected)

        if done:
            self.selected = None
