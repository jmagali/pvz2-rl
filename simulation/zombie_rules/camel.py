"""Camel Zombies: walk in a row, linked to each other. If one of them has to stop, so do the ones behind it."""

# How far apart they walk, and up to which distance they still belong together, in cells
GAP = 0.8
LINK = 1.1

# The other camels in its row that belong to the same group
def linked(game, zombie):
    camels = sorted((z for z in game.in_row[zombie.row] if z.name == zombie.name and z.health > 0), key=lambda z: z.x)
    place, first, last = camels.index(zombie), 0, len(camels)
    for i in range(1, len(camels)):
        if camels[i].x - camels[i - 1].x > LINK:
            if i <= place:
                first = i
            else:
                last = min(last, i)
    return camels[first:place], camels[place + 1:last]

# They come at the same time, so each one lines up behind the others
def spawned(game, zombie):
    others = [z.x for z in game.in_row[zombie.row] if z.name == zombie.name and z is not zombie and z.x >= game.cols]
    zombie.x = max(others, default=zombie.x - GAP) + GAP

def act(game, zombie, time):
    ahead, _ = linked(game, zombie) if zombie in game.in_row[zombie.row] else ([], [])
    if any(other.eating or other.frozen or other.stunned for other in ahead):
        zombie.eating = False
        return True
    return False

# What holds or slows one of them does the same to the others
def cooled(game, zombie):
    share(game, zombie)

def held(game, zombie):
    share(game, zombie)

def share(game, zombie):
    if zombie not in game.in_row[zombie.row]:
        return
    for group in linked(game, zombie):
        for other in group:
            other.frozen, other.stunned = max(other.frozen, zombie.frozen), max(other.stunned, zombie.stunned)
            other.chilled = max(other.chilled, zombie.chilled)

# Which part of the camel is on its sign: 0 for the head, 1 for a hump and 2 for the tail. From 170 health on the sign is gone.
def look(game, zombie):
    if zombie.health <= 170:
        return 3
    ahead, behind = linked(game, zombie) if zombie in game.in_row[zombie.row] else ([], [])
    return 0 if not ahead else 1 if behind else 2

RULES = {"spawned": spawned, "act": act, "held": held, "cooled": cooled, "look": look}
