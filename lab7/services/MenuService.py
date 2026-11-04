from interfaces import IPriceble
from repositories import MenuRepository

def validateId(id: int , repository: MenuRepositroy )-> int:
	return id if id is not None else len(self.repository.all())+1

class MenuService:
	def __init__(self , repository: MenuRepository):
		self.repository = repository

	def add_pricebleItem(self ,item: IPriceble)-> IPriceble:
		item.id = validateId( item.id , self.repository)
		self.repository.add(item)
		
	def get_item(self , id:int)-> IPriceble:
		return self.repository.get(id)