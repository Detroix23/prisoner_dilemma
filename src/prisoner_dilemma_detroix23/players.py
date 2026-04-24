"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/players.py
"""

from prisoner_dilemma_detroix23.definitions import Strategy


class Player:
	"""
	# `Player` of the prisoner dilemma.
	"""
	_strategy: Strategy
	score: int

	def __init__(self, strategy: Strategy) -> None:
		self._strategy = strategy
		self.score = 0
	
	def play(self) -> bool:
		"""
		Make the player choose between:
		- `True`: collaboration;
		- `False`: cheating.
		"""
		return self._strategy()
	