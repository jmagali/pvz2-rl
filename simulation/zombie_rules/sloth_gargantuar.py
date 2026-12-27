"""Sloth Gargantuar: throws one Yeti Imp at 80%, 60% and 40% of its health."""
from simulation.zombie_rules.shared import gargantuar

RULES = gargantuar("yeti_imp", (0.8, 0.6, 0.4))
