from repositories import MenuRepository
from calculator import Calculator, NoDiscount
from notifiers import NotifierMethod
from models import Order, OrderItem , OrderStatus
from delivery import DeliveryMethod


class OrderService:
	
	def getOrder(self, orderId:int) -> Order:
		if orderId not in self.orders:
			raise KeyError(f"Заказ {orderId} не найден")
		return self.orders[orderId]

	def __init__(self , repository:MenuRepository , calculator:Calculator , notifier: NotifierMethod, logger: LogMethod):
		self.repository = repository
		self.calculator = calculator
		self.notifier = notifier
		self.logger = logger
		self.orders: dict[int, Order] ={}

	def createOrder(self, delivery: DeliveryMethod, items : list[OrderItem])-> Order:
		order = Order()
		for item in items:
			pricebleItem = self.repository.get(item.item.id)			
			order.add_item(item)

		order.delivery = delivery
		self.orders[order.orderId] = order

		self.notifier.notify(f"Заказ  создан: {order}\n+\nДоставка: {order.delivery.name()}, цена доставки: {order.delivery.cost()}\n=\nСуммарная цена без скидочки: {self.orderTotal(order.orderId,NoDiscount() )}",self.logger)
		return order

	def change_status(self , orderId: int, newStatus: OrderStatus)-> None:
		order = self.getOrder(orderId)
		if not self.isValidTransition(order.status , newStatus):
			raise ValueError(f"Недопустимый переход {order.status.value} > {newStatus.value}")
		
		order.set_status(newStatus)
		self.notifier.notify(f"Заказ {order}\nСменил статут на {newStatus}")
		
	def orderTotal(self, orderId: int,  discount: DiscountMethod )->float:
		order = self.getOrder(orderId)
		return self.calculator.calculateTotal(order, discount)

	def cancelOrder(self, orderId:int)->None:
		self.change_status(orderId, OrderStatus.cancelled )

	@staticmethod
	def isValidTransition(old: OrderStatus, new: OrderStatus) -> bool:
		allowed = {
			OrderStatus.diagnosed: {OrderStatus.accepted, OrderStatus.cancelled},
			OrderStatus.accepted: {OrderStatus.ready},
			OrderStatus.ready: set(),
			OrderStatus.cancelled: set(),
			OrderStatus.repaired: set()
		}
		return new in allowed[old]
