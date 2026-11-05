from interfaces import IDelivery

class DroneDelivery(IDelivery):

	def __init__(self , price: float = 500):
		self.price = price

	def name(self) ->str:
		return "Доставка дроном"

	def cost(self):
		return self.price

	def timeForDeliveryMinutes(self) -> int:
		return 15