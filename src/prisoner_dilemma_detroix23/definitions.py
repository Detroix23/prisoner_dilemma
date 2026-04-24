"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/definitions.py
"""

from typing import Callable

History = list[tuple[bool, int]]
Strategy = Callable[[History, History], bool]
""" 
From the player `History` (1) and the opponent `History` (2), decide a play.

Returns `True` to _collaborate_, `False` to _cheat_. 
"""
