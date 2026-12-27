"""Special rules of the plants from Player's House. See plant_rules/__init__.py."""
from simulation.plant_rules.shared import explode_when_armed

RULES = {
    "potatomine": {"stepped_on": explode_when_armed}
}
