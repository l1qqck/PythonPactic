from .OrderItem import OrderItem
from delivery import DeliveryMethod
from .enums import OrderStatus

class Order:
	nextId = 1

	def __init__(self):
		self.orderId = Order.nextId
		Order.nextId +=1
		self.items : list[OrderItem] = []
		self.status = OrderStatus.diagnosed
		self.delivery : DeliveryMethod | None = None

	def __repr__(self) -> str:
		lines = [f"Заказ с номером: {self.orderId} {self.status}"]
		for item in self.items:
			lines.append(f"{item.get_type} : {item.item.name} , цена штучки: {item.item.price}, в количестве: {item.count}, цена без скидки и доставки: {item.totalCost}")
		return "\n".join(lines)

	def add_item(self , item: OrderItem) -> None:
		if self.status == OrderStatus.cancelled :
			raise RuntimeError("Нельзя добавить блюдо в отменённый заказ")
		if not isinstance(item, OrderItem):
			raise ValueError("нельзя добавлять в заказ другие предметы")
		self.items.append(item)

	def set_status(self , new_status: OrderStatus) -> None:
		self.status = new_status