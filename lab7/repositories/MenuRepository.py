from abc import ABC , abstractmethod
from interfaces import IPriceble

class MenuRepository(ABC):
	@abstractmethod
	def add(self , pricebleItem: IPriceble):
		pass

	@abstractmethod
	def get(self , id: int) -> IPriceble | None :
		pass

	@abstractmethod
	def all(self) -> list[IPriceble]:
		pass
		