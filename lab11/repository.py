import psycopg

DB = "host=localhost port=5432 dbname=lab11 user=appuser password='lab11'"

class Storage:  
	@staticmethod
	def get_dishes():
		with psycopg.connect(DB) as conn:

			with conn.cursor() as cur:
				cur.execute(
					"SELECT id, name, price, description, category FROM dishes"
				)

				rows = cur.fetchall()

			result = [
				{"id": r[0], "name": r[1], "price": r[2], "description": r[3], "category": r[4]}
				for r in rows
			]

			return result

	@staticmethod
	def save_dish(name , price, description , category):
		with psycopg.connect(DB) as conn:
			with conn.cursor() as cur:
				cur.execute(
					"""
					INSERT INTO dishes (name, price, description, category)
					VALUES (%s, %s, %s, %s)
					RETURNING id
					""",
					(name, price, description, category),
				)
				dish_id = cur.fetchone()[0]
				conn.commit()

		return dish_id
	@staticmethod
	def get_by_id(dish_id):
		with psycopg.connect(DB) as conn:
			with conn.cursor() as cur:
				cur.execute(
					"SELECT id, name, price, description, category FROM dishes WHERE id = %s",
					(dish_id,),
				)
				row = cur.fetchone()

			if row is None:
				return None

		return {"id": row[0], "name": row[1], "price": row[2], "description": row[3], "category": row[4]}

	@staticmethod
	def patch_dish(dish_id, data):
		with psycopg.connect(DB) as conn:
			with conn.cursor() as cur:
				cur.execute("SELECT id FROM dishes WHERE id = %s", (dish_id,))

				if cur.fetchone() is None:
					return None

				fields = []
				params = []

				if "name" in data:
					fields.append("name = %s")
					params.append(data["name"])

				if "price" in data:
					fields.append("price = %s")
					params.append(data["price"])

				if "description" in data:
					fields.append("description = %s")
					params.append(data["description"])

				if "category" in data:
					fields.append("category = %s")
					params.append(data["category"])

				if fields:
					sql = f"UPDATE dishes SET {', '.join(fields)} WHERE id = %s"
					params.append(dish_id)
					cur.execute(sql, tuple(params))
					conn.commit()

		return get_by_id(dish_id)

	@staticmethod
	def delete_dish(dish_id):
		with psycopg.connect(DB) as conn:
			with conn.cursor() as cur:
				cur.execute("DELETE FROM dishes WHERE id = %s", (dish_id,))
				conn.commit()
				deleted = cur.rowcount
		return deleted