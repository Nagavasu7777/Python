import mysql.connector

db_con_obj = mysql.connector.connect(
host = "localhost",
user = "root",
database = "mydb",
password = "Vasu@5351"

)

cur_obj = db_con_obj.cursor()
print("db connected successfully")