from enum import Enum

class PriceableItemType(Enum):
	dish = "блюдо"
	drink = "напиток"
	dessert = "десерт"

class Events(Enum):
	addOrderItem = "добавил новый предмет в заказ"
	createOrder = "создали заказ"