import socket
import threading
import service
from storage import Storage
from models import Product

HOST = "localhost"
PORT = 3000

products = {}
next_id = 1
lock = threading.Lock()

# Загрузка при старте
try:
	data = Storage.pullFromStorage()
	for item in data:
		products[item["product_id"]] = Product(
			item["product_id"], item["name"], item["price"], item["version"]
		)
	next_id = max(products.keys()) + 1 if products else 1
except Exception as e:
	print(f"Warning: startup error: {e}")


def handle_client(connection):
	global next_id, products

	try:
		while True:
			message = service.recv_json(connection)
			if message is None:
				break

			action = message.get("action")
			response = {"status": "error", "message": "unknown action"}

			match action:
				case "create":
					with lock:
						p = message.get("product", {})
						product = Product(
    							next_id,
							p.get("name", ""),
							p.get("price", 0),
							p.get("version", "")   # проверьте models.py
						)

						products[next_id] = product
						Storage.sendToStorage(product.to_dict())

						response = {"status": "ok", "product": product.to_dict()}
						next_id += 1

				case "get_all":
					response = {"status": "ok", "products": [p.to_dict() for p in products.values()]}

				case "get":
					product_id = message.get("product_id")
					product = products.get(product_id)

					if product:
						response = {"status": "ok", "product": product.to_dict()}
					else:
						response = {"status": "error", "message": "not found"}

				case "update":
					with lock:
						newName = message.get("new_name")
						
						product_id = message.get("product_id")
						product = products.get(product_id)
						
						if product is not None:
							product.name = newName

							Storage.sendToStorage(product.to_dict())
							response = {"status": "ok", "message": "updated", "product": product.to_dict()}
						else:
							response = {"status": "error", "message": "not found"}
												
				case "delete":
					with lock:
						product_id = message.get("product_id")

						product = products.get(product_id)
						if product is not None:
							del products[product_id]
							
							data = Storage.pullFromStorage()
							data = [item for item in data if item.get("id") != product_id]
							Storage.save(data)	

							response = {"status": "ok", "message": "deleted", "id": product_id}
						else:
							response = {"status": "error", "message": "not found"}	
				case "search":
					minPrice = message.get("min_price")
					maxPrice = message.get("max_price")

					productsList = [product for product in products.values() if (product.price> minPrice )and (product.price< maxPrice )]

					response = {"status": "ok", "message": f"from {minPrice } <---> {maxPrice }", "products": [product.to_dict() for product in productsList]} 
				case _:
					response = {"status": "error", "message": "unknown action"}

			service.send_json(connection, response)

	except Exception as e:
		print(f"Error: {e}")
	finally:
		connection.close()


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
	server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

	server.bind((HOST, PORT))
	server.listen()
	print(f"Server: {HOST}:{PORT} (press Ctrl+C to stop)")
	while True:
		conn, addr = server.accept()
		threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
	
