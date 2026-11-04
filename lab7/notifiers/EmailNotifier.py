from .NotifierMethod import NotifierMethod
from ui import LogMethod

class EmailNotifier(NotifierMethod):
	def __init__(self, email):
		self.email = email

	def notify(self, message: str , logger: LogMethod):
		logger.log(f"На email: {email}, отправлено сообщение: {message}")
		