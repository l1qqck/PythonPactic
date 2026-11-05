from typing import Protocol

class IDelivery(Protocol):
	def name(self) -> str:
		...

	def cost(self) -> float:
		...

	def timeForDeliveryMinutes(self) -> int:
		...