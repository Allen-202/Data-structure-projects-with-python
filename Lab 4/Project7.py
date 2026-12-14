class ShoppingCart:
    def __init__(self, tax_rate=0.16):
        self.cart = {}
        self.tax_rate = tax_rate

    # 1 & 9. Add a product (prevents duplicate entries by updating quantity)
    def add_product(self, product_id, name, price, quantity=1):
        if quantity <= 0:
            return False
        if product_id in self.cart:
            self.cart[product_id]["quantity"] += quantity
            return True
        self.cart[product_id] = {
            "name": name,
            "price": price,
            "quantity": quantity
        }
        return True

    # 2. Remove a product
    def remove_product(self, product_id):
        if product_id in self.cart:
            del self.cart[product_id]
            return True
        return False

    # 3. Change quantity
    def change_quantity(self, product_id, new_quantity):
        if product_id not in self.cart:
            return False
        if new_quantity <= 0:
            del self.cart[product_id]
            return True
        self.cart[product_id]["quantity"] = new_quantity
        return True

    # 4. Display cart
    def display_cart(self):
        if not self.cart:
            print("Your cart is empty.")
            return
        for product_id, item in self.cart.items():
            line_total = item["price"] * item["quantity"]
            print(f"{product_id} - {item['name']} | Price: {item['price']} | Qty: {item['quantity']} | Total: {line_total}")

    # 5. Calculate subtotal
    def calculate_subtotal(self):
        subtotal = 0
        for item in self.cart.values():
            subtotal += item["price"] * item["quantity"]
        return subtotal

    # 6. Calculate tax
    def calculate_tax(self):
        return self.calculate_subtotal() * self.tax_rate

    # 7. Calculate total
    def calculate_total(self):
        return self.calculate_subtotal() + self.calculate_tax()

    # 8. Search for a product
    def search_product(self, product_id):
        if product_id in self.cart:
            return self.cart[product_id]
        return None


cart = ShoppingCart(tax_rate=0.16)
cart.add_product("P001", "Keyboard", 2500, 2)
cart.add_product("P002", "Mouse", 1200, 1)
cart.add_product("P001", "Keyboard", 2500, 1)  # Adds to existing P001 quantity

cart.display_cart()
print("Subtotal:", cart.calculate_subtotal())
print("Tax:", cart.calculate_tax())
print("Total:", cart.calculate_total())

cart.change_quantity("P002", 3)
print("Search P002:", cart.search_product("P002"))
cart.remove_product("P002")
cart.display_cart()