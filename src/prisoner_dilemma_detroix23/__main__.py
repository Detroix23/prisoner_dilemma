"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/__main__.py
"""

from prisoner_dilemma_detroix23 import defaults, players, duel


def main() -> None:
	"""
	Main entry point.
	"""

	test_duels1()


def test_duels1() -> None:
	"""
	Test dilemma duels.
	"""
	duel1 = duel.Duel(
		rounds_max=5,
		gains=defaults.RULE_I1_G3,
		player1=players.Player(defaults.ALWAYS_COLLABORATE),
		player2=players.Player(defaults.ALWAYS_CHEAT),
	)

	print(f"duel1: {duel1.run()}")

main()
