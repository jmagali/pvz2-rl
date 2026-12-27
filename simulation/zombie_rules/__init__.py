"""What zombies do that their stats in attributes/zombies can't describe.

Every zombie with rules has a file with its name in here, which is found by itself. That file has
RULES = {moment: function}. game.py calls the functions at these moments:

    spawned(game, zombie)               It just came onto the lawn.
    act(game, zombie, time)             Every tick in which it can move. "time" is how much of the tick it can use, in seconds.
                                        Returns True if it does nothing else in this tick, such as walking or eating.
    held(game, zombie)                  Every tick in which ice, a stun or something else holds it.
    meets(game, zombie, plant, time)    It touches this plant, also one that zombies walk over. Returns True if it does
                                        nothing else in this tick. Without this, it eats the plant if that is in the way.
    landed(game, zombie)                It just came down after flying through the air. See Game.throw.
    hurt(game, zombie, amount, fire)    It takes damage. Returns how much of it really hurts.
    cooled(game, zombie)                Something cold hit it.
    buttered(game, zombie)              Butter hit it.
    struck(game, zombie, projectile)    A projectile is about to hit it. Returns True if it stops that.
    covers(game, zombie, projectile, start, end)    A projectile flies from x = start to x = end in this tick, anywhere on the
                                        lawn. Returns True if this zombie stops it.
    unmetal(game, zombie)               Magnet-shroom took its metal. Without this, it turns into another zombie.
    died(game, zombie)                  It just died. Not called when a lawn mower got it.
    look(game, zombie)                  Returns which version of its drawing to show. Only the window asks for this.

The functions use the methods of Game without an underscore, such as game.add_zombie or game.crush. They must not import
game.py, because game.py imports them. Units and small classes come from pieces.py.

A zombie that brings others, such as an imp, only does so if those exist. So the files of any zombie can be deleted
without breaking the others.
"""
from importlib import import_module
from pathlib import Path

ZOMBIE_MOMENTS = (
    "spawned", "act", "held", "meets", "landed", "hurt", "cooled", "buttered", "struck", "covers", "unmetal", "died", "look"
)

ZOMBIE_RULES = {}
for path in sorted(Path(__file__).parent.glob("*.py")):
    if path.stem not in ("__init__", "shared"):
        rules = import_module(f"simulation.zombie_rules.{path.stem}").RULES
        # A typing mistake would otherwise go unnoticed, because the rule would simply never be used
        if not set(rules) <= set(ZOMBIE_MOMENTS):
            raise ValueError(f"The rules of {path.stem} have an unknown moment")
        ZOMBIE_RULES[path.stem] = rules
