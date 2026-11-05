from interfaces import INotify
from observers import NotifyObserver

class EmailNotifier(INotify , NotifyObserver):
	def __init__(self, email: str):
		self.email = email

	def notify(self , message:str):
		print(f"На email: {self.email} отправлено сообщение:\n{message}")