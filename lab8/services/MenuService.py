from interfaces import IPriceable, IRepository

def validateId(id: int , repository: IRepository )-> int:
	return id if id is not None else len(self.repository.all())+1

class MenuService:
	def __init__(self , repository: IRepository ):
		self.repository = repository

	def add_priceableItem(self ,item: IPriceble)-> IPriceble:
		item.Id = validateId( item.Id , self.repository)
		self.repository.add(item)
		
	def get_item(self , id:int)-> IPriceble:
		return self.repository.get(id)

	def get_all(self)->list[ IPriceable ]:
		return self.repository.all()