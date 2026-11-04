from models import OrderItem, Dish, Drink
from calculator import Calculator, NoDiscount, PercentageDiscount
from notifiers import SmsNotifier, EmailNotifier
from delivery import DroneDelivery
from services import MenuService, OrderService
from repositories import MemoryRepository
from ui import ConsoleLog


repository = MemoryRepository()

repository.add(Dish("Борщик", 200, 1))
repository.add(Dish("Пельмеши", 170, 2))
repository.add(Drink("Чайок", 50, 3))

for item in repository.all():
	print(item.name)

menuService = MenuService(repository)
calculator = Calculator()
notifier = SmsNotifier("+7 952 999 02 31")

orderService = OrderService(repository , calculator , notifier, ConsoleLog())

delivery = DroneDelivery()
order = orderService.createOrder(delivery,[ OrderItem(repository.get(1), 4)])

discount = PercentageDiscount(25)
print(orderService.orderTotal(order.orderId , discount))


