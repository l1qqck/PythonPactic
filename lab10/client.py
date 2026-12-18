import requests

def check_input_int() -> Int:
	while True:
		try:
			product_id = int(input())
		except ValueError:
			print("Id товара - целочисленное значение")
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
		
	print("------menu------\n1.создать товар\n2.показать все товары\n3.показать товар по id\n4.обновить имя товара\n5.удалить товар\n6.показать товары по диапазону цены\n7.ВЫХОД")
	method = input(": ")

	match method:
		case "1": 
			url = "http://localhost:3000/api/dish"

			name = input("\nВведите наименование блюда: ")
			print("\nВведите цену товара:")
			price = check_input_float()
			version = input("\nВведите версию блюда: ")

			description = input("\nВведите описание блюда: ")

			category = input("\nВведите категорию блюда: ")
										
			payload = {"name": name, "price": price, "description": description, "category": category}
			response = requests.post(url, json=payload)

			print(response.status_code)
			print(response.json())

		case "2":
			url = "http://localhost:3000/api/dish"
			
			response = requests.get(url)

			print(response.status_code)
			print(response.json())
		case "3":
			print("\nВведите id блюда:")
			product_id = check_input_int()
	
			product_id = str(product_id)
			url = "http://localhost:3000/api/dish/" + product_id
			
			response = requests.get(url)

			print(response.status_code)
			print(response.json())
		case "4":
			print("\nВведите id товара:")
			product_id = check_input_int()

			name = input("\nВведите новое имя блюда: ")
			
			product_id = str(product_id)
			url = "http://localhost:3000/api/dish/" + product_id

			payload = {"name": name}
			
			response = requests.patch(url, json=payload)

			print(response.status_code)
			print(response.json())
		case "5":
			print("\nВведите id блюда:")
			product_id = check_input_int()

			product_id = str(product_id)
			url = "http://localhost:3000/api/dish/" + product_id
	
			response = requests.delete(url)

			print(response.status_code)
		case "6":
			category = input("\nВведите категорию блюда: ")

			url = "http://localhost:3000/api/dish/" + category

			response = requests.get(url)

			print(response.status_code)
			print(response.json())
		case "7":
			break
		case _:
			continue

