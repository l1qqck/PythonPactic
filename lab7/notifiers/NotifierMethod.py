from abc import ABC, abstractmethod

class NotifierMethod(ABC):
	def __init__(self, name : str):
		self.name = name
	
	@abstractmethod
	def notify(self, message: str)-> None:
		pass
		
		