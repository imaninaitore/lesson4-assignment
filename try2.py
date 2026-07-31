#DICTIONARIES
#TRY IT OUT 
#sum items in a dictionary
numbers = {
    "a": 10,
    "b": 20,
    "c": 30
}

total = 0

for value in numbers.values():
    total += value

print("The sum is:", total)

#add, update and delete functions on a dictionary
# Create a dictionary with existing products
inventory = {
    "Laptop": {
        "price": 50000,
        "quantity": 5
    },
    "Phone": {
        "price": 30000,
        "quantity": 10
    },
    "Tablet": {
        "price": 20000,
        "quantity": 7
    }
}

while True:
    print("\nInventory:")
    print(inventory)

    print("\nChoose an action:")
    print("1. Add product")
    print("2. Update product")
    print("3. Remove product")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add product
    if choice == "1":
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))

        inventory[name] = {
            "price": price,
            "quantity": quantity
        }

        print("Product added successfully.")

    # Update product
    elif choice == "2":
        name = input("Enter product name to update: ")

        if name in inventory:
            price = float(input("Enter new price: "))
            quantity = int(input("Enter new quantity: "))

            inventory[name]["price"] = price
            inventory[name]["quantity"] = quantity

            print("Product updated successfully.")
        else:
            print("Product not found.")

    # Remove product
    elif choice == "3":
        name = input("Enter product name to remove: ")

        if name in inventory:
            del inventory[name]
            print("Product removed successfully.")
        else:
            print("Product not found.")

    # Exit
    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

#nested dictionaries
company = {
    "IT": {
        "name": "John",
        "role": "Developer"
    },
    "HR": {
        "name": "Mary",
        "role": "Manager"
    },
    "Finance": {
        "name": "Peter",
        "role": "Accountant"
    }
}

print(company)

def identical_items(set1, set2):
    return set1 & set2

#testing identical items in sets
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

result = identical_items(set1, set2)

print("Identical items:", result)