class Restaurant:

    def __init__(self):
        self.menu = {
            "Pizza": 250,
            "Burger": 120,
            "Pasta": 180,
            "Sandwich": 100,
            "Coffee": 80,
            "Tea": 40,
            "Cold Drink": 60
        }
        self.order = {}

    def show_menu(self):
        print("\n========== MENU ==========")
        for item, price in self.menu.items():
            print(f"{item} : ₹{price}")
        

    def take_order(self):
        while True:
            item = input("\nEnter Item Name : ").title()

            if item in self.menu:
                qty = int(input("Enter Quantity : "))

                if item in self.order:
                    self.order[item] += qty
                else:
                    self.order[item] = qty

                print("Item Added Successfully.")
            else:
                print("Item Not Available.")

            choice = input("Do you want to order more? (yes/no): ").lower()

            if choice != "yes":
                break

    def cancel_order(self):
        while True:

            if len(self.order) == 0:
                print("\nNo items to cancel.")
                break

            print("\nYour Ordered Items")
            for item, qty in self.order.items():
                print(item, "x", qty)

            choice = input("\nDo you want to cancel any item? (yes/no): ").lower()

            if choice == "yes":
                item = input("Enter Item Name : ").title()

                if item in self.order:

                    qty = int(input("Enter Quantity to Cancel : "))

                    if qty >= self.order[item]:
                        del self.order[item]
                        print("Item Removed Successfully.")
                    else:
                        self.order[item] -= qty
                        print("Quantity Updated Successfully.")

                else:
                    print("Item not found in your order.")

            else:
                break

    def generate_bill(self):

        print("\n-------- BILL ----------")

        total = 0

        for item, qty in self.order.items():
            price = self.menu[item]
            amount = price * qty
            total += amount
            print(f"{item:} {qty} x ₹{price} = ₹{amount}")

        
        print("Total Bill : ₹", total)
        
        print("Thank You! Visit Again.")

obj = Restaurant()

while True:

    print("\n====== RESTAURANT MANAGEMENT SYSTEM ======")
    print("1. Show Menu")
    print("2. Order Food")
    print("3. Cancel Item")
    print("4. Generate Bill")
    print("5. Exit")

    choice = input("Enter Your Choice : ")

    if choice == "1":
        obj.show_menu()

    elif choice == "2":
        obj.take_order()

    elif choice == "3":
        obj.cancel_order()

    elif choice == "4":
        obj.generate_bill()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")