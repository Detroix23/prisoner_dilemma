"""
# Prisoner dilemma.
/src/prisoner_dilemma_detroix23/rules.py
"""

class Prizes:
	"""
	# Prizes for {cheat; collaborate} combinations and input cost.
	Parameters:
	- `input_cost`: `int`: _i_;
	- `win_gain`: `int`: _g_;
	"""
	input_cost: int
	win_gain: int

	def __init__(
		self,
		input_cost: int,
		win_gain: int,
	) -> None:
		self.input_cost = input_cost
		self.win_gain = win_gain
	