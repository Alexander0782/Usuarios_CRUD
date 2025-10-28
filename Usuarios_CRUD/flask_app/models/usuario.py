from flask_app.config.mysqlconnection import connectToMySQL

class Usuario:
	db = 'nombre_de_tu_base_de_datos'  # ¡Cambia esto al nombre de tu BD!
    
	def __init__(self, data):
		self.id = data['id']
		self.first_name = data['first_name']
		self.last_name = data['last_name']
		self.email = data['email']
		self.created_at = data['created_at']
		self.updated_at = data['updated_at']

	@classmethod
	def save(cls, data):
		query = """
		INSERT INTO users (first_name, last_name, email)
		VALUES (%(first_name)s, %(last_name)s, %(email)s);
		"""
		return connectToMySQL(cls.db).query_db(query, data)

	@classmethod
	def get_all(cls):
		query = "SELECT * FROM users;"
		results = connectToMySQL(cls.db).query_db(query)
		users = [cls(user) for user in results]
		return users

	@classmethod
	def get_one(cls, user_id):
		query = "SELECT * FROM users WHERE id = %(id)s;"
		data = {'id': user_id}
		result = connectToMySQL(cls.db).query_db(query, data)
		return cls(result[0]) if result else None
    
	@classmethod
	def update(cls, data):
		query = """
		UPDATE users SET first_name=%(first_name)s, last_name=%(last_name)s, email=%(email)s
		WHERE id = %(id)s;
		"""
		return connectToMySQL(cls.db).query_db(query, data)
    
	@classmethod
	def delete(cls, user_id):
		query = "DELETE FROM users WHERE id = %(id)s;"
		data = {'id': user_id}
		return connectToMySQL(cls.db).query_db(query, data)
