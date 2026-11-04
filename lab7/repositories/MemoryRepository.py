from .MenuRepository import MenuRepository
from interfaces import IPriceble

class MemoryRepository(MenuRepository):
	def __init__(self):
		self.listOfPricebleItems : dict[int,IPriceble] = {}

	def add(self , pricebleItem: IPriceble) -> None:
		if pricebleItem.id in self.listOfPricebleItems:
			raise ValueError(f"Такой товар уже имеется в меню")
		self.listOfPricebleItems[pricebleItem.id] = pricebleItem

	def get(self , id: int) -> IPriceble | None :
		return self.listOfPricebleItems.get(id)

	def all(self) -> list[IPriceble]:
		return list(self.listOfPricebleItems.values())