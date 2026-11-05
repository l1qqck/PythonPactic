from typing import Protocol

class NotifyObserver(Protocol):
	def update(self , event, message):
		...