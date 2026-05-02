from user import user
from admin import admin


admin = admin()
user = user()

while True:
    print("1.admin")
    print("2.user")
    print("3.exit")

    choice = int(input("enter choice :--"))

    if choice == 1:
        admin.add_product()

    elif choice == 2:
        user.view_products()

        
        while True:
            print("\n1.View Products\n2.Place Order\n3.Back")
            u = input("Enter choice: ")

            if u == "1":
                user.view_products()

            elif u == "2":
                user.place_order()

            elif u == "3":
                break

    elif choice == 3:
        break
    else:
        print("invalid choice")
