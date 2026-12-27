"""Imp Dragon Zombie: fire and fiery explosions do nothing to him."""

RULES = {"hurt": lambda game, zombie, amount, fire: 0 if fire else amount}
