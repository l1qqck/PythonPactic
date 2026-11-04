from .LogMethod import LogMethod

class ConsoleLog(LogMethod):
	def log(self, message):
		print(f"[LOG] ... {message}")