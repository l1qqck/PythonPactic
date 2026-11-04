from .DiscountMethod import DiscountMethod
from delivery import DeliveryMethod
from models import Order


class Calculator:
	def calculateTotal(self , order: Order ,  discount: DiscountMethod ) -> float:
		totalOrderPrice = sum(item.totalCost for item in order.items)
		totalDeliveryPrice = order.delivery.cost()
		return discount.apply(totalOrderPrice+ totalDeliveryPrice)