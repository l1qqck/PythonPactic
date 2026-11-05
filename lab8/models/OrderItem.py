from interfaces import IPriceable

class OrderItem:
	def __init__(self, priceableItem : IPriceable , count: int = 1):
		self.priceableItem = priceableItem
		self.count = count

	@property
	def total(self) -> float:
		return self.count * self.priceableItem.price
	