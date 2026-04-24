"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/players.py
"""

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
	from prisoner_dilemma_detroix23 import duels
from prisoner_dilemma_detroix23.definitions import Strategy, History


class Player:
	"""
	# `Player` of the prisoner dilemma.
	"""
	HISTORY_COLLABORATE: str = "Collaboration"
	HISTORY_CHEAT: str = "Cheat"
	HISTORY_SEPARATOR: str = ": "


	duel: Optional['duels.Duel']
	identifier: Optional[int]
	name: str
	score: int
	_strategy: Strategy
	_last_play: bool
	_history: History
	""" Moves history, recording (action, score) for every rounds."""

	def __init__(
		self, 
		strategy: Strategy, 
		name: str = "", 
		duel: Optional['duels.Duel'] = None,
		identifier: Optional[int] = None,
	) -> None:
		"""
		Initialize a `Player` with mandatory:
		- `strategy`: function to determine how to choose the play.

		Non mandatory at initialization, but required to `play`:
		- `duel`: game context, instance of `Duel`;
		- `identifier`: unique identifier inside a `Duel`.

		Non mandatory:
		- `name`: string to represent the `Player` when printing.
		"""
		self.duel = duel
		self.identifier = identifier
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
		return "\n".join([
			f"| {self.HISTORY_COLLABORATE if r[0] else self.HISTORY_CHEAT}{self.HISTORY_SEPARATOR}{r[1]} |" 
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
		if self.identifier is None:
			raise ValueError("players.Player.play() `self.identifier` is `None`: no context.")

		history_other: History
		if self.identifier == 1:
			history_other = self.duel.player2.get_history()
		elif self.identifier == 2:
			history_other = self.duel.player1.get_history()
		else:
			raise ValueError(f"players.Player.play() `self.identifier` is ({self.identifier}): out of scope.")

		self._last_play = self._strategy(self.get_history(), history_other)
		return self._last_play
	