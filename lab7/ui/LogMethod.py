from abc import ABC, abstractmethod

class LogMethod(ABC):
	@abstractmethod
	def log(self, message: str) -> None:
		pass