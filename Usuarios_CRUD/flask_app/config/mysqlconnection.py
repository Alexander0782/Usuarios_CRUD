import pymysql.cursors
import os

class MySQLConnection:
	def __init__(self, db):
		self.connection = pymysql.connect(
			host=os.environ.get('DB_HOST', 'localhost'),
			user=os.environ.get('DB_USER', 'root'),
			password=os.environ.get('DB_PASSWORD', ''),
			db=db,
			charset='utf8mb4',
			cursorclass=pymysql.cursors.DictCursor,
			autocommit=True
		)

	def query_db(self, query, data=None):
		with self.connection.cursor() as cursor:
			try:
				query = cursor.mogrify(query, data)
				print("Running Query:", query)
                
				cursor.execute(query, data)
				if query.lower().startswith('insert'):
					self.connection.commit()
					return cursor.lastrowid
				elif query.lower().startswith('select'):
					return cursor.fetchall()
				else:
					self.connection.commit()
					return cursor.rowcount
			except Exception as e:
				print("Something went wrong", e)
				return False

def connectToMySQL(db):
	return MySQLConnection(db)
