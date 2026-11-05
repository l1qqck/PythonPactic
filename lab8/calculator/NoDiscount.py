from interfaces import IDiscount

class NoDiscount(IDiscount):
	def apply(self , total: float) -> float:
		return total