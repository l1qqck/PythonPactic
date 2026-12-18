import requests

def check_input_int() -> Int:
	while True:
		try:
			product_id = int(input())
		except ValueError:
			print("Id блюда - целочисленное значение")
			continue
		break
	return product_id

def check_input_float() ->float:
	while True:
		try:
			price = float(input())
		except ValueError:
			print("Введите числовое значение")
			continue
		break
	return price

while True:
	print("------menu------\n1.создать блюдо\n2.показать все \n3.показать блюдо по id\n4.обновить имя блюда\n5.удалить блюдо\n6.______\n7.ВЫХОД")
	method = input(": ")
	
	match method:
		case "1": 
			name = input("\nВведите наименование блюда: ")
			print("\nВведите цену блюда:")
			price = check_input_float()
			description = input("\nВведите описание блюда: ")
			category= input("\nВведите категорию блюда: ")
					
			url = "http://localhost:3000/api/dish"		
			data = {"name": name, "price": price, "description": description, "category": category}
			response = requests.post(url , json=data)											
		case "2":
			url = "http://localhost:3000/api/dish"
			response = requests.get(url)
		case "3":
			print("\nВведите id блюда:")
			dish_id = check_input_int()

			url = f"http://localhost:3000/api/dish/{dish_id}"

			response = requests.get(url)
		case "4":
			dish_id = int(input("ID блюда: "))
			url = f"http://localhost:3000/api/dish/{dish_id}"

			data = {}

			name = input("Новое имя (Enter — пропустить): ").strip()
			if name:
				data["name"] = name

			price = input("Новая цена (Enter — пропустить): ").strip()
			if price:
				try:
					data["price"] = float(price)
				except ValueError:
					print("Не число")
					data = {}  # отменяем

			description = input("Описание (Enter — пропустить): ").strip()
			if description:
				data["description"] = description

			category = input("Категория (Enter — пропустить): ").strip()
			if category:
				data["category"] = category

			if not data:
				print("Нет полей для изменения — запрос не отправлен.")
			else:	
				response = requests.post(url, json=data)
		case "5":
			print("\nВведите id товара:")
			product_id = check_input_int()

			url = f"http://localhost:3000/api/dish/{dish_id}"
			response = requests.post(url)
		case "6":
			print("Введите категорию товара: ")
			category = input("")
			
			url = f"http://localhost:3000/api/dish/{category}"
			response = requests.get(url)
		case "7":
			break
		case _:
			continue

	print(response.status_code)
	print(response.json())

