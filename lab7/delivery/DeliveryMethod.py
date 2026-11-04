from abc import ABC, abstractmethod

class DeliveryMethod(ABC):
	@abstractmethod
	def name(self) -> str:
		...

	@abstractmethod
	def cost(self) -> float:
		...

	@abstractmethod
	def timeForDeliveryMinutes(self) -> int:
		...