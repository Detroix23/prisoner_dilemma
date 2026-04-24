"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/players.py
"""

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
	from prisoner_dilemma_detroix23 import duels
from prisoner_dilemma_detroix23.definitions import Strategy


class Player:
	"""
	# `Player` of the prisoner dilemma.
	"""
	HISTORY_COLLABORATE: str = "Collaboration"
	HISTORY_CHEAT: str = "Cheat"
	HISTORY_SEPARATOR: str = ": "


	duel: Optional['duels.Duel']
	name: str
	score: int
	_strategy: Strategy
	_last_play: bool
	_history: list[tuple[bool, int]]
	""" Moves history, recording (action, score) for every rounds."""

	def __init__(
		self, 
		strategy: Strategy, 
		name: str = "", 
		duel: Optional['duels.Duel'] = None
	) -> None:
		self.duel = duel
		self.name = name
		self._strategy = strategy
		self.score = 0
		self._last_play = True
		self._history = []
	
	def clone(self) -> 'Player':
		"""
		Returns an unlinked cloned `Player`, copying `strategy` and `name`.
		"""
		return Player(self._strategy, self.name)

	def get_history(self) -> list[tuple[bool, int]]:
		return self._history

	def update_history(self) -> None:
		"""
		Append to `history`: (`last_play`, `score`).
		"""
		self._history.append((self._last_play, self.score))

	def display_history(self) -> str:
		"""
		Return a formatted string of history.
		"""
		return ",\n".join([
			f"{self.HISTORY_COLLABORATE if r[0] else self.HISTORY_CHEAT}{self.HISTORY_SEPARATOR}{r[1]}" 
			for r in self._history
		])


	def play(self) -> bool:
		"""
		Make the player choose between:
		- `True`: collaboration;
		- `False`: cheating.
		"""
		if self.duel is None:
			raise ValueError("players.Player.play() `self.duel` is `None`: no context.")

		self._last_play = self._strategy()
		return self._last_play
	