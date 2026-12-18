class Dish:
	def __init__(self , id , name , price , description , category):
		self.id = id			
		self.name = name
		self.price = price
		self.description= description
		self.category = category

	def to_dict(self):
		return {
			"id": self.id,
			"name": self.name,
			"price": self.price,
			"description": self.description,
			"category": self.category
		}