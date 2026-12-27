"""The board of a Surfer Zombie. It sticks in the ground where he crushed a plant, and stops straight shots."""
from simulation.zombie_rules.shared import stand_still

RULES = {"act": stand_still}
