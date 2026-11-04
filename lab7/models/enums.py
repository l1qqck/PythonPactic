from enum import Enum

class OrderStatus(Enum):
	accepted = "принят"
	diagnosed = "пуст"
	repaired = "ремонтируется"
	ready = "готов"
	cancelled = "отменен"