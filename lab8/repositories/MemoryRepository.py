from interfaces import IPriceable, IRepository

class MemoryRepository(IRepository):
	def __init__(self):
		self.listOfPricebleItems : dict[int,IPriceble] = {}

	def add(self , pricebleItem: IPriceble) -> None:
		if pricebleItem.Id in self.listOfPricebleItems:
			raise ValueError(f"Такой товар уже имеется в меню")
		self.listOfPricebleItems[pricebleItem.Id] = pricebleItem

	def get(self , id: int) -> IPriceble | None :
		return self.listOfPricebleItems.get(id)

	def all(self) -> list[IPriceble]:
		return list(self.listOfPricebleItems.values())