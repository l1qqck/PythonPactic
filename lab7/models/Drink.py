from dataclasses import dataclass
from interfaces import IPriceble

@dataclass
class Drink(IPriceble):	
	name: str
	price: float
	id : int
	
	def get_type(self) ->str:
		return "напиток"