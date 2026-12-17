from database.db import connect_database
connection = connect_database()
print("Database connection has been established successfully!.")
connection.close()