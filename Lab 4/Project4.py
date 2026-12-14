class ContactManager:
    def __init__(self):
        self.contacts = {}

    # ADD
    def add_contact(self, name, phone, email, address):
        if name in self.contacts:
            return False
        self.contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }
        return True

    # SEARCH
    def search_contact(self, name):
        if name in self.contacts:
            return self.contacts[name]
        return None

    # UPDATE
    def update_contact(self, name, phone=None, email=None, address=None):
        if name not in self.contacts:
            return False
        if phone is not None:
            self.contacts[name]["phone"] = phone
        if email is not None:
            self.contacts[name]["email"] = email
        if address is not None:
            self.contacts[name]["address"] = address
        return True

    # DELETE
    def delete_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            return True
        return False

    # DISPLAY
    def display_contacts(self):
        if not self.contacts:
            print("No contacts found.")
            return
        for name, details in self.contacts.items():
            print(f"Name: {name}")
            print(f"  Phone: {details['phone']}")
            print(f"  Email: {details['email']}")
            print(f"  Address: {details['address']}")


manager = ContactManager()
manager.add_contact("John", "0722000000", "john@example.com", "Nakuru")
manager.add_contact("Mary", "0786958628", "mary@example.com", "Njoro")

print("Search John:", manager.search_contact("John"))
manager.update_contact("John", phone="0765837445", address="Eldoret")
manager.display_contacts()

manager.delete_contact("Mary")
print("After deleting Mary:")
manager.display_contacts()