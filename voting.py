import getpass
import re
from datetime import datetime

class Medicine:
    def __init__(self, name, place, category, quantity, price, expiry_date):
        self.name = name
        self.place = place
        self.category = category
        self.quantity = quantity
        self.price = price
        self.expiry_date = datetime.strptime(expiry_date, "%Y-%m-%d")  # Expiry date format: YYYY-MM-DD

    def is_expired(self):
        return datetime.now() > self.expiry_date

    def display_info(self):
        print(f"Name: {self.name}, Place: {self.place}, Category: {self.category}, Quantity: {self.quantity}, Price: {self.price}, Expiry Date: {self.expiry_date.date()}")

class Pharmacy:
    def __init__(self):
        self.medicines = []

    def remove_expired_medicines(self):
        self.medicines = [med for med in self.medicines if not med.is_expired()]

    def add_medicine(self):
        name = input("Enter medicine name: ").lower()
        place = input("Enter place/block: ")
        category = input("Enter category: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
        expiry_date = input("Enter expiry date (YYYY-MM-DD): ")
        self.medicines.append(Medicine(name, place, category, quantity, price, expiry_date))

    def find_medicine_by_name(self):
        self.remove_expired_medicines()
        search_name = input("Enter medicine name to find: ").lower()
        for med in self.medicines:
            if med.name == search_name:
                med.display_info()
                return
        print("Medicine not found.")

    def find_medicine_by_category(self):
        self.remove_expired_medicines()
        search_category = input("Enter category to find medicines: ")
        found = False
        for med in self.medicines:
            if med.category == search_category:
                med.display_info()
                found = True
        if not found:
            print("No medicines found in this category.")

    def add_quantity(self):
        self.remove_expired_medicines()
        name = input("Enter medicine name to add quantity: ").lower()
        for med in self.medicines:
            if med.name == name:
                if med.is_expired():
                    print(f"Cannot add quantity. {med.name} has expired on {med.expiry_date.date()} and has been removed.")
                    return
                add_qty = int(input("Enter quantity to add: "))
                med.quantity += add_qty
                print(f"Updated quantity of {med.name}: {med.quantity}")
                return
        print("Medicine not found.")

class Bill:
    def __init__(self):
        self.items = []

    def add_item(self, medicine_name, quantity):
        self.items.append((medicine_name, quantity))

    def calculate_price(self, pharmacy):
        pharmacy.remove_expired_medicines()
        total_price = 0
        for med_name, qty in self.items:
            for med in pharmacy.medicines:
                if med.name == med_name:
                    if qty <= med.quantity:
                        total_price += med.price * qty
                        med.quantity -= qty
                    else:
                        print(f"Only {med.quantity} {med_name} available! You need {qty - med.quantity} more.")
                        total_price += med.price * med.quantity
                        med.quantity = 0
        discount = 0.04 if total_price >= 500 else 0
        total_price *= (1 - discount)
        print(f"Total Amount: {total_price}")

class Login:
    def __init__(self):
        self.users = {}
    
    def is_valid_password(self, password):
        if not re.search(r"[A-Z]", password):
            print("Password must contain at least one uppercase letter!")
            return False
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            print("Password must contain at least one special character!")
            return False
        if len(re.findall(r"\d", password)) < 3:
            print("Password must contain at least three digits!")
            return False
        return True
    
    def signup(self):
        username = input("Enter a new username: ")
        if username in self.users:
            print("Username already exists! Try another.")
            return
        while True:
            password = getpass.getpass("Enter a new password: ")
            if self.is_valid_password(password):
                self.users[username] = password
                print("Signup successful! Now login.")
                break
    
    def login(self):
        attempts = 0
        while attempts < 3:
            print("1. Enter Username & Password\n2. Exit to Main Menu")
            option = input("Choose an option: ")
            if option == "2":
                print("Returning to main menu...")
                return False
            elif option == "1":
                username = input("Enter username: ")
                password = getpass.getpass("Enter password: ")
                if username in self.users and self.users[username] == password:
                    print("Login Successfully..\n")
                    return True
                else:
                    print("Invalid username or password! Try again.")
                    attempts += 1
        print("Too many failed attempts! Returning to main menu.")
        return False

def main():
    login = Login()
    while True:
        print("1. Sign Up\n2. Login")
        choice = input("Enter your choice: ")
        if choice == "1":
            login.signup()
        elif choice == "2":
            if not login.login():
                continue
            break
        else:
            print("Invalid choice! Try again.")

    pharmacy = Pharmacy()
    bill = Bill()

    while True:
        print("1. Add medicine\n2. Find medicine by name\n3. Find medicine by category\n4. Make a bill\n5. Change password\n6. Add quantity\n7. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            pharmacy.add_medicine()
        elif choice == "2":
            pharmacy.find_medicine_by_name()
        elif choice == "3":
            pharmacy.find_medicine_by_category()
        elif choice == "4":
            name = input("Enter medicine name: ").lower()
            qty = int(input("Enter quantity: "))
            bill.add_item(name, qty)
            bill.calculate_price(pharmacy)
        elif choice == "5":
            login.update()
        elif choice == "6":
            pharmacy.add_quantity()
        elif choice == "7":
            print("See you soon!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()