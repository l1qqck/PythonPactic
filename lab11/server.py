from flask import Flask, request, jsonify
from repository import Storage

HOST = "localhost"
PORT = 3000

app = Flask(__name__)

@app.post("/api/dish")        
def create():
	data = request.get_json(silent=True)
	if data is None: return jsonify({"status": "error" , "message": "excepted JSON"}), 400

	dish_id = Storage.save_dish(data.get("name", ""),data.get("price", 0),data.get("description", ""),data.get("category", ""))
	
	return jsonify({"status": "ok", "dish": Storage.get_by_id(dish_id)})


@app.get("/api/dish")
def get():
	return jsonify({"status": "ok", "dishes": Storage.get_dishes()})

@app.get("/api/dish/<int:dish_id>")
def get_dish(dish_id):
	dish = Storage.get_by_id(dish_id)
	if dish is None: return jsonify({"status": "error", "message": "Not found"}), 404
	return jsonify({"status": "ok" , "dish": dish})

@app.patch("/api/dish/<int:dish_id>")
def refactor_dish(dish_id):
	data = request.get_json(silent=True)
	if data is None:
		return jsonify({"status": "error", "message": "expected JSON"}), 400
	
	dish = Storage.patch_dish(dish_id, data)
	return jsonify({"status": "ok", "dish": dish})


@app.delete("/api/dish/<int:dish_id>")
def delete_dish(dish_id):
		deleted_dish = Storage.delete_dish(dish_id)
		if deleted_dish == 0:
			return jsonify({"status": "error", "message": "not found"}), 404

		return jsonify({"status": "ok", "message": "deleted"}), 204

@app.get("/api/dish/<string:category>")
def dish_category_list(category):
	print(category)
	return jsonify({"status": "ok", "dishes": [dish for dish in Storage.get_dishes() if dish["category"].lower() == category.lower()]})
			

if __name__ == "__main__":
	app.run(host=HOST,port=PORT)