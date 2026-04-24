"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/__main__.py
"""

from prisoner_dilemma_detroix23 import defaults, duels


def main() -> None:
	"""
	Main entry point.
	"""

	test_duels1()


def test_duels1() -> None:
	"""
	Test dilemma duels.
	"""
	duel1 = duels.Duel(
		rounds_max=5,
		gains=defaults.RULE_I1_G3,
		player1=defaults.PLAYER_RANDOM50.clone(),
		player2=defaults.PLAYER_RANDOM50.clone(),
	)

	duel1.run()
	print(duel1)

main()
