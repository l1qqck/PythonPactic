from dataclasses import dataclass
from interfaces import IPriceble

@dataclass
class OrderItem:
	item :IPriceble
	count: int = 1
	
	@property
	def totalCost(self)-> float:
		return self.item.price * self.count

	@property
	def get_type(self)->str:
		return self.item.get_type