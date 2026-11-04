from .DiscountMethod import DiscountMethod

class PercentageDiscount(DiscountMethod):
	def __init__(self , percent: int):
		self.percent = percent

	def apply(self , total: float) -> float:
		return total * (1 - self.percent/100)