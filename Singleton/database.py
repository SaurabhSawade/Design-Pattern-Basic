from databasecls import Database_connection
db1 = Database_connection()
db2 = Database_connection()
db3 = Database_connection()

print(db1.get_db_name())
print(db2.get_db_name())
print(db3.get_db_name())
print(db1 == db2 == db3)