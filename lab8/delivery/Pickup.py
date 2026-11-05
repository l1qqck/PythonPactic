from interfaces import IDelivery

class Pickup(IDelivery):
	def name(self) -> str:
		return "Самовывоз"

	def cost(self) -> float:
		return 0

	def timeForDeliveryMinutes(self) -> int:
		return 0