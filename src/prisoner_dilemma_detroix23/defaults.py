"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/defaults.py
"""

import random
from typing import Final

from prisoner_dilemma_detroix23 import rules, players
from prisoner_dilemma_detroix23.definitions import Strategy

ALWAYS_CHEAT: Final[Strategy] = lambda _1, _2: False
ALWAYS_COLLABORATE: Final[Strategy] = lambda _1, _2: True
RANDOM50: Final[Strategy] = lambda _1, _2: random.randint(0, 1) == 1
COPYCAT: Final[Strategy] = lambda _, opponent_history: (
	True if len(opponent_history) == 0 
	else opponent_history[-1][0]
)

RULE_I1_G3: Final[rules.Prizes] = rules.Prizes(
	input_cost=1,
	win_gain=3
)

PLAYER_ALWAYS_COLLABORATE = players.Player(ALWAYS_COLLABORATE, name="Always collaborate")
PLAYER_ALWAYS_CHEAT = players.Player(ALWAYS_CHEAT, name="Always cheat")
PLAYER_RANDOM50 = players.Player(RANDOM50, name="Random 0.5")
PLAYER_COPYCAT = players.Player(COPYCAT, name="Copy last")
