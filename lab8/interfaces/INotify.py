from typing import Protocol

class INotify(Protocol):
	def notify(self, message: str)-> None:
		...