stock = {
    "Keyboard": 25,
    "Mouse": 40,
    "Monitor": 15,
    "Printer": 10,
    "USB Cable": 60,
    "Headphones": 30
}

prices = {
    "Keyboard": 800,
    "Mouse": 400,
    "Monitor": 7500,
    "Printer": 5500,
    "USB Cable": 150,
    "Headphones": 1200
}

print("===== HARDWARE SHOP INVENTORY =====")
print("Item Name\tUnits in Stock")

for item, units in stock.items():
    print(item, "\t\t", units)

while True:
    print("\n-------- Hardware Shop Menu ---------")
    print("1. Sale")
    print("2. Restock")
    print("3. Report")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        item = input("Enter item name: ")

        if item in stock:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                 print("Please enter a valid quantity.")

            elif quantity <= stock[item]:
                 stock[item] = stock[item] - quantity  

                 bill = prices[item]*quantity

                 print("\n------ Sale Bill --------")
                 print("Item:",item)
                 print("Quantity:",quantity)
                 print("Price per unit: Rs.",prices[item])
                 print("Total Bill: Rs.",bill)
                 print("Remaining Stock: ",stock[item])
            else:
                print("Not enough stock")
        else:
            print("Not available")
    elif choice == "2":
        item = input("Enter an item name: ")
        units = int(input("Enter unit of stock:"))

        if units <= 0:
            print("Please enter a valid number of units.")

        elif item in stock:   
            stock[item] = stock[item] + units
            print("Restock successful!")
            print("Updated stock:", stock[item])
        else:
            price = int(input("Enter price per unit: Rs."))
            if price <= 0:
                print("Please enter a valid price.")
            else:
                stock[item] = units
                prices[item] = price

                print("New item added successfully!")
                print("Item: ",item)
                print("Price per unit: Rs.", prices[item])
                print("Updated stock: ",stock[item])
    elif choice == "3":
        print("\n------ Inventory Report ---------")
        print("\nItems with fewer than 10 units:")
        for item, units in stock.items():
            if units < 10:
                print(item, "-", units)
            print("\nTOtal units in stock:",sum(stock.values()))
            print("\nAll item names:")
            print(", ".join(stock.keys()))

    elif choice == "4":
        print("Thank you for visiting!")
        break
    else:
        print("Invalid choice! Please try again.")