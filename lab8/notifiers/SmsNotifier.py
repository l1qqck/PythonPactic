from interfaces import INotify
from observers import NotifyObserver

class SmsNotifier(INotify , NotifyObserver):
	def __init__(self, telephoneNumber: str):
		self.telephoneNumber = telephoneNumber

	def update(self, event: str , message: str):
		self.notify(message)

	def notify(self , message:str):
		print(f"На телефон: {self.telephoneNumber} отправлено SMS-сообщение:\n{message}")