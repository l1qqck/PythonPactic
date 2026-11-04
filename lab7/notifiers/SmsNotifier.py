from .NotifierMethod import NotifierMethod
from ui import LogMethod

class SmsNotifier(NotifierMethod):
	def __init__(self, number: str):
		super().__init__("SMS")
		self.number = number

	def notify(self , message :str , logger: LogMethod):
		logger.log(f"На номер телефона: {self.number}, пришло сообщение: {message}")
		
		