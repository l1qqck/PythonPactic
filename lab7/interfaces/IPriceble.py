from typing import Protocol, runtime_checkable

@runtime_checkable
class IPriceble(Protocol):
	name: str
	price: float
	id : int
	
	@property
	def get_type(self) ->str:
		...

	def __post_init__(self):
		if self.price < 0:
			raise ValueError("Цена не может быть отрицательной")