from typing import Protocol

class IPriceable(Protocol):
	def __init__(self,name : str, price : float, Id: int):
		self.name = name
		self.price = price
		self.Id = Id

	@property
	def type(self) -> str:
		...
