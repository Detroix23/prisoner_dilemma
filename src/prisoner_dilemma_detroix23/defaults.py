"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/defaults.py
"""

import random
from typing import Final

from prisoner_dilemma_detroix23 import rules
from prisoner_dilemma_detroix23.definitions import Strategy

ALWAYS_CHEAT: Final[Strategy] = lambda: False
ALWAYS_COLLABORATE: Final[Strategy] = lambda: True
RANDOM50: Final[Strategy] = lambda: random.randint(0, 1) == 1

RULE_I1_G3: Final[rules.Prizes] = rules.Prizes(
	input_cost=1,
	win_gain=3
)
