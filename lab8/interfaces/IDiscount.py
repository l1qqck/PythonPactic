from typing import Protocol

class IDiscount(Protocol):
	def apply(self , totalCost: float) -> float:
		...
	