class Product():
	def __init__(self, product_id , name , price , version):
		self.product_id = product_id
		self.name = name
		self.price = price
		self.version = version

	def to_dict(self):
		return {
			"product_id": self.product_id,
			"name": self.name,
			"price": self.price,
			"version": self.version
		}