class InventorySystem:
    def __init__(self):
        self.inventory = {}

    # 1️⃣ Add Product
    def add_product(self, name, price, quantity):
        if name in self.inventory:
            print("Product already exists. Updating quantity.")
            self.inventory[name]["quantity"] += quantity
        else:
            self.inventory[name] = {
                "price": price,
                "quantity": quantity
            }
        print("Product added successfully!")

    # 2️⃣ Remove Product
    def remove_product(self, name):
        if name in self.inventory:
            del self.inventory[name]
            print("Product removed successfully!")
        else:
            print("Product not found!")

    # 3️⃣ Search Product
    def search_product(self, name):
        if name in self.inventory:
            product = self.inventory[name]
            print(f"Product: {name}")
            print(f"Price: {product['price']}")
            print(f"Quantity: {product['quantity']}")
        else:
            print("Product not found!")

    # 4️⃣ Update Stock
    def update_stock(self, name, quantity):
        if name in self.inventory:
            self.inventory[name]["quantity"] = quantity
            print("Stock updated successfully!")
        else:
            print("Product not found!")

    # 5️⃣ View Inventory
    def view_inventory(self):
        if not self.inventory:
            print("Inventory is empty.")
        else:
            print("\n--- Inventory List ---")
            for name, details in self.inventory.items():
                print(f"{name} | Price: {details['price']} | Quantity: {details['quantity']}")

    # 6️⃣ Total Inventory Value
    def total_value(self):
        total = 0
        for details in self.inventory.values():
            total += details["price"] * details["quantity"]
        print(f"Total Inventory Value: {total}")


# ----------------------------
# Menu Driven Program
# ----------------------------

inventory = InventorySystem()

while True:
    print("\n--- Inventory Management System ---")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. Search Product")
    print("4. Update Stock")
    print("5. View Inventory")
    print("6. Total Inventory Value")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter product name: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        inventory.add_product(name, price, quantity)

    elif choice == "2":
        name = input("Enter product name to remove: ")
        inventory.remove_product(name)

    elif choice == "3":
        name = input("Enter product name to search: ")
        inventory.search_product(name)

    elif choice == "4":
        name = input("Enter product name: ")
        quantity = int(input("Enter new quantity: "))
        inventory.update_stock(name, quantity)

    elif choice == "5":
        inventory.view_inventory()

    elif choice == "6":
        inventory.total_value()

    elif choice == "7":
        print("Exiting system...")
        break

    else:
        print("Invalid choice! Try again.")
