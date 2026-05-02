import mysql.connector

db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database = "ecommerce",
    password = "Vasu@5351",


)

cur = db.cursor()
print("DBconnection successfully")




cur.execute("""
    create table if not exists product(
         product_id int primary key AUTO_INCREMENT ,
            name varchar(50) not null,
            price decimal(10,2) not null,
            stock int not null

            
               
            
            
            
)
""")
db.commit()

print("table created successfully")

cur.execute("""
CREATE TABLE IF NOT EXISTS orders(
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT,
    quantity INT
)
""")

db.commit()
print("orders table created")