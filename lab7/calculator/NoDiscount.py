from .DiscountMethod import DiscountMethod

class NoDiscount(DiscountMethod):
	def apply(self , total: float) -> float:
		return total