from .DeliveryMethod import DeliveryMethod

class CourierDelivery(DeliveryMethod):
	def __init__(self, priceKm  : float = 75, price : float= 250 , km : float = 0, speedKmM: float = 50):
		self.priceKm = priceKm
		self.price = price
		self.km = km

	def name(self) -> str:
		return "Доставка курьером"

	def cost(self) -> float:
		return self.price + self.priceKm * self.km

	def timeForDeliveryMinutes(self) -> int:
		return 30 + int(km/speedKmM)