from DBconnection import db,cur

class user():

    def view_products(self):
        cur.execute("select* from product")
        data = cur.fetchall()

        print("\navailabla product")
        for row in data:
         print(f"{row[0]:<3} | {row[1]:<15} | {row[2]:.2f} | {row[3]}")




    def place_order(self):
        pid = int(input("Enter product ID: "))
        qty = int(input("Enter quantity: "))

        
        cur.execute("SELECT stock FROM product WHERE product_id=%s", (pid,))
        result = cur.fetchone()

        
        if result is None:
            print("Product not found ")
            return

        stock = result[0]

        if qty > stock:
            print("Out of stock ")
        else:
           
            cur.execute(
                "UPDATE product SET stock=stock-%s WHERE product_id=%s",
                (qty, pid)
            )

           
            cur.execute(
                "INSERT INTO orders(product_id, quantity) VALUES (%s,%s)",
                (pid, qty)
            )

db.commit()
print("Order placed successfully ")         

        
    

   