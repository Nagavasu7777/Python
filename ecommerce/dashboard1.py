from admin import admin
from user import user

class Dashboard:

    def __init__(self):
        self.admin = admin()
        self.user = user()

    def start(self):
        while True:
            print("\n===== MAIN DASHBOARD =====")
            print("1. Admin")
            print("2. User")
            print("3. Exit")

            choice = input("Enter choice: ")

            
            if choice == "1":
                while True:
                    print("\n--- ADMIN DASHBOARD ---")
                    print("1. Add Product")
                    print("2. Back")

                    ch = input("Enter choice: ")

                    if ch == "1":
                        self.admin.add_product()

                    elif ch == "2":
                        break

                    else:
                        print("Invalid choice ")

            
            elif choice == "2":
                while True:
                    print("\n--- USER DASHBOARD ---")
                    print("1. View Products")
                    print("2. Place Order")
                    print("3. Back")

                    ch = input("Enter choice: ")

                    if ch == "1":
                        self.user.view_products()

                    elif ch == "2":
                        self.user.place_order()

                    elif ch == "3":
                        break

                    else:
                        print("Invalid choice ")

          
            elif choice == "3":
                print("Thank you 🙏")
                break

            else:
                print("Invalid choice ")