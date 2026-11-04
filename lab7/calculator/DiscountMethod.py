from abc import ABC, abstractmethod

class DiscountMethod(ABC):
	@abstractmethod
	def apply(self , totalCost: float) -> float:
		pass
	