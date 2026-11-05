from interfaces import IPriceable

class Dessert(IPriceable):
	def __init__(self, name: str, price: float, Id: int):
		self.name = name
		self.price = price
		self.Id = Id

	@property
	def type(self) ->str:
		return "десерт"

	def __repr__(self) -> str:
		return f"{self.type} {self.name} цена одного: {self.price}"