from interfaces import IDelivery, IDiscount
from models import Order


class Calculator:
	def calculateTotal(self , order: Order ,  discount: IDiscount) -> float:
		totalOrderPrice = sum(item.total for item in order.orderItems)
		totalDeliveryPrice = order.delivery.cost()
		return discount.apply(totalOrderPrice+ totalDeliveryPrice)