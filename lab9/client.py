import socket
import service

HOST = "localhost"
PORT = 3000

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


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
	sock.connect((HOST , PORT))
	while True:
		
		print("------menu------\n1.создать товар\n2.показать все товары\n3.показать товар по id\n4.обновить имя товара\n5.удалить товар\n6.показать товары по диапазону цены\n7.ВЫХОД")
		method = input(": ")
	
		match method:
			case "1": 
				name = input("\nВведите наименование товара: ")
				print("\nВведите цену товара:")
				price = check_input_float()
				version = input("\nВведите версию товара: ")
																
				request = {"action": "create", "product": {"name": name, "price": price, "version": version}}
		
			case "2":
				request = {"action": "get_all"}
			case "3":
				print("\nВведите id товара:")
				product_id = check_input_int()
				request = {"action": "get", "product_id": product_id}
			case "4":
				print("\nВведите id товара:")
				product_id = check_input_int()

				name = input("\nВведите новое имя товара: ")
				request = {"action": "update", "product_id": product_id , "new_name": name}
			case "5":
				print("\nВведите id товара:")
				product_id = check_input_int()

				request = {"action": "delete", "product_id": product_id}
			case "6":
				print("\nВведите минимальную цену товара:")
				min_price = check_input_float()
				print("\nВведите максимальную цену товара:")
				max_price = check_input_float()

				request = {"action": "search" , "min_price": min_price, "max_price": max_price}
			case "7":
				break
			case _:
				continue
		service.send_json(sock, request)
		response = service.recv_json(sock)
		print(response)
