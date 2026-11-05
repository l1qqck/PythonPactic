from interfaces import IPriceable
from notifiers import SmsNotifier, EmailNotifier
from factories import PriceableFactory
from models import PriceableItemType, OrderItem
from calculator import Calculator, NoDiscount, PercentageDiscount
from delivery import DroneDelivery, Pickup, CourierDelivery
from services import *
from repositories import *

dish1 = PriceableFactory.createItem(PriceableItemType.dish, "борщик", 200)
dish2 = PriceableFactory.createItem(PriceableItemType.dish, "пельмеши", 170)
drink1 = PriceableFactory.createItem(PriceableItemType.drink, "чайок", 50)
drink2 = PriceableFactory.createItem(PriceableItemType.drink, "кофейок", 60)
dessert = PriceableFactory.createItem(PriceableItemType.dessert, "мороженка", 120)
#print(dish)

repository = MemoryRepository()

menuService = MenuService(repository)
menuService.add_priceableItem(dish1)
menuService.add_priceableItem(dish2)
menuService.add_priceableItem(drink1)
menuService.add_priceableItem(drink2)
menuService.add_priceableItem(dessert)

for item in menuService.get_all():
	print(f" {item.Id} \t {item}")


orderService = OrderService(repository , Calculator())

deliveryMethod = CourierDelivery(km=10)
notifier = SmsNotifier("+7 654 732 20 19")
order = orderService.createOrder(deliveryMethod, [OrderItem(menuService.get_item(2), 2), OrderItem(menuService.get_item(4)), OrderItem(menuService.get_item(5))],[notifier] )

percent = 35
print(f"Итоговая цена со скидкой в percent процентов: {orderService.orderTotal(1, PercentageDiscount(percent))}")