from DBconnection import db,cur

class admin:

    def add_product(self):
        name = input("enter product name:---")
        price = int(input("enter price:--"))
        stock =int(input("enter stock:--"))

        cur.execute(
            "insert into product(name,price,stock)values(%s,%s,%s)",
            (name,price,stock)
        

        )

db.commit()
print("enter values into product")
 



