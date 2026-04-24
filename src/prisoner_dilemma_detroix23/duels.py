"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/duels.py
"""

from prisoner_dilemma_detroix23 import rules, players

class Duel:
	"""
	# Simulate a `Duel` dilemma with 2 opponents. 
	"""
	rounds_max: int
	gains: rules.Prizes
	player1: players.Player
	player2: players.Player

	def __init__(
		self, 
		rounds_max: int,
		gains: rules.Prizes,
		player1: players.Player, 
		player2: players.Player,
	) -> None:
		"""
		Initialize the `Duel` but doesn't run it.
		"""
		self.rounds_max = rounds_max
		self.gains = gains
		self.player1 = player1
		self.player2 = player2
		# Set context.
		self.player1.duel = self
		self.player1.identifier = 1
		self.player2.duel = self
		self.player2.identifier = 2

	def __str__(self) -> str:
		return f"""Duel.
result: s1={self.player1.score}, s2={self.player2.score}
history:
- player1 {self.player1.name}: 
{self.player1.display_history()}
- player2 {self.player2.name}: 
{self.player2.display_history()}
"""

	def run(self) -> tuple[int, int]:
		"""
		Make players play against each other, with their respective strategies.

		Return the score: `(player1, player2)`.
		"""
		play1: bool
		play2: bool
		gain1: int
		gain2: int
		rounds: int = 0

		while rounds < self.rounds_max:
			gain1 = 0
			gain2 = 0
			play1 = self.player1.play()
			play2 = self.player2.play()

			if play1:
				gain1 -= self.gains.input_cost
				gain2 += self.gains.win_gain
			
			if play2:
				gain2 -= self.gains.input_cost
				gain1 += self.gains.win_gain

			self.player1.score += gain1
			self.player2.score += gain2
			self.player1.update_history()
			self.player2.update_history()
			rounds += 1

		return (self.player1.score, self.player2.score)
