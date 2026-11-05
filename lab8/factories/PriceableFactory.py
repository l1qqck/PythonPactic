from interfaces import IPriceable
from models import Dish, Drink, Dessert , PriceableItemType

class PriceableFactory:
	nextId = 1

	@staticmethod
	def createItem( priceableItemType :PriceableItemType , priceableItemName:str , priceableItemPrice: float )->IPriceable|None:
		PriceableFactory.nextId +=1
		match priceableItemType:
			case PriceableItemType.dish: return Dish(priceableItemName , priceableItemPrice ,PriceableFactory.nextId)
			case PriceableItemType.drink: return Drink(priceableItemName , priceableItemPrice ,PriceableFactory.nextId)
			case PriceableItemType.dessert: return Dessert(priceableItemName , priceableItemPrice ,PriceableFactory.nextId)
			case _:return None