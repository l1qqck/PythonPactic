from .OrderItem import OrderItem
from .Enums import Events
from interfaces import IDelivery
from observers import NotifyObserver

class Order:
	nextId = 1
	def __init__(self, observers : list[NotifyObserver]):
		self.Id = Order.nextId
		Order.nextId += 1

		self.orderItems : list[OrderItem] = []
		self.delivery : IDelivery | None = None
		self.observers : list[NotifyObserver] = observers

		for observer in self.observers:
			observer.update(Events.createOrder, f"Заказ создан:\n{self}")
		
	def __repr__(self) -> str:
		lines = [f"Заказ с номером: {self.Id}"]
		for orderItem in self.orderItems:
			lines.append(f"{orderItem.priceableItem.type} : {orderItem.priceableItem.name} , цена штучки: {orderItem.priceableItem.price}, в количестве: {orderItem.count}, цена без скидки и доставки: {orderItem.total}")
		return "\n".join(lines)

	def addOrderItem(self, orderItem : OrderItem):
		if not isinstance(orderItem , OrderItem):
			raise ValueError("нельзя добавлять в заказ ничего кроме orderItem")
		self.orderItems.append(orderItem)
		for observer in self.observers:
			observer.update(Events.addOrderItem , f"Заказ обновлен:\n{self}")
