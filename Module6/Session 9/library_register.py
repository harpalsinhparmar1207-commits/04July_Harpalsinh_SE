shelf = ["Atitude Is Everything",
        "Power Of Subconsious Mind",
        "Ikigai",
        "Psychology Of Money",
        "Atomic Habits",
        "48 Laws",
        "How To Become Confident",
        "Half Love Story",]

while True:
    print("\n====Library Menu====")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Exit")

    choice = input("Enter the choice: ")
    if choice == "1":
        print("\nBooks available on the shelf:")
        
        for book in shelf:
            print("-", book)
    elif choice == "2":
        title = input("Enter the book title to issue:")

        if title in shelf:
            shelf.remove(title)
            print("Book issued successfully:",title)
        else:
            print("Sorry! This book is not available on the shelf.")
    elif choice == "3":
        print("Thank you for visiting the library!")
        break
    else:
        print("Invalid chioce! Please try again.")