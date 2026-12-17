import sqlite3
def connect_database():
    connection = sqlite3.connect('database/fincore.db')
    return connection   