from typing import Protocol

class IRepository(Protocol):
	def add(self , pricebleItem: IPriceble)->None:
		...

	def get(self , id: int) -> IPriceble | None :
		...

	def all(self) -> list[IPriceble]:
		...
		