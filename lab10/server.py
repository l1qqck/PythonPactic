from flask import Flask, request, jsonify
from repository import Storage
from models import Dish


HOST = "localhost"
PORT = 3000

app = Flask(__name__)

dishes = {}
next_id = 1

try:
	data = Storage.pullFromStorage()
	for item in data:
		dishes[item["id"]] = Dish(
			item["id"], item["name"], item["price"], item["description"], item["category"]
		)
	next_id = max(dishes.keys()) + 1 if dishes else 1
except Exception as e:
	print(f"Warning: startup error: {e}")


@app.post("/api/dish")        
def create():
	global next_id

	data = request.get_json(silent=True)
	if data is None: return jsonify({"status": "error" , "message": "excepted JSON"}), 400

	dish = Dish(
		next_id,
		data.get("name", ""),
		data.get("price", 0),
		data.get("description", ""),
		data.get("category", "")
	)

	dishes[next_id] = dish
	Storage.sendToStorage(dish.to_dict())
	next_id +=1
	
	return jsonify({"status": "ok", "dish": dish.to_dict()})


@app.get("/api/dish")
def get():
	return jsonify({"status": "ok", "dishes": [dish.to_dict() for dish in dishes.values()]})

@app.get("/api/dish/<int:dish_id>")
def get_dish(dish_id):
	dish = dishes.get(dish_id)
	if dish is None: return jsonify({"status": "error", "message": "Not found"}), 404
	return jsonify({"status": "ok" , "dish": dish.to_dict()})

@app.patch("/api/dish/<int:dish_id>")
def refactor_dish(dish_id):
	data = request.get_json(silent=True)
	if data is None:
		return jsonify({"status": "error", "message": "expected JSON"}), 400

	
	if dish_id not in dishes:
		return jsonify({"status": "error", "message": "not found"}), 404

	dish = dishes[dish_id]

	if "name" in data:
		dish.name = data["name"]
	if "price" in data:
		dish.price = data["price"]
	if "description" in data:
		dish.description = data["description"]
	if "category" in data:
		dish.category = data["category"]
	
	saved = Storage.pullFromStorage()
	saved = [item for item in saved if item.get("id") != dish_id]
	saved.append(dish.to_dict())
	Storage.save(saved)

	return jsonify({"status": "ok", "product": dish.to_dict()}), 200


@app.delete("/api/dish/<int:dish_id>")
def delete_dish(dish_id):
	
	if dish_id not in dishes:
		return jsonify({"status": "error", "message": "not found"}), 404

	del dishes[dish_id]

	saved = Storage.pullFromStorage()
	saved = [item for item in saved if item.get("id") != dish_id]
	Storage.save(saved)

	return jsonify({"status": "ok", "message": "deleted"}), 204

@app.get("/api/dish/<string:category>")
def dish_category_list(category):
	print(category)
	return jsonify({"status": "ok", "dishes": [dish.to_dict() for dish in dishes.values() if dish.category.lower() == category.lower()]})
			

if __name__ == "__main__":
	app.run(host=HOST,port=PORT)