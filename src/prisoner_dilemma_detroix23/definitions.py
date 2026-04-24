"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/definitions.py
"""

from typing import Callable

Strategy = Callable[[], bool]
""" Returns `True` to _collaborate_, `False` to _cheat_. """
