from calculator import Calculator
from models import Order, OrderItem
from interfaces import IRepository, INotify, IDelivery

class OrderService:
	
	def getOrder(self, orderId:int) -> Order:
		if orderId not in self.orders:
			raise KeyError(f"Заказ {orderId} не найден")
		return self.orders[orderId]

	def __init__(self , repository: IRepository , calculator:Calculator):
		self.repository = repository
		self.calculator = calculator
		self.orders: dict[int, Order] ={}

	def createOrder(self, delivery: IDelivery, items : list[OrderItem], notifier : INotify)-> Order:
		order = Order(notifier)
		for item in items:
			pricebleItem = self.repository.get(item.priceableItem.Id)			
			order.addOrderItem(item)

		order.delivery = delivery
		self.orders[order.Id] = order
		return order
		
	def orderTotal(self, orderId: int,  discount: DiscountMethod )->float:
		order = self.getOrder(orderId)
		return self.calculator.calculateTotal(order, discount)



