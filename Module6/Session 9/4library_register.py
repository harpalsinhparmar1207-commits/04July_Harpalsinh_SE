# Library Register

# List of 8 fictional books
shelf = [
    "The Lost Kingdom",
    "Mystery of the Moon",
    "Journey to Mars",
    "The Secret Garden",
    "Adventures of Leo",
    "The Magic Forest",
    "Beyond the Stars",
    "The Hidden Treasure"
]

while True:
    print("\n===== LIBRARY MENU =====")
    print("1. Show shelf")
    print("2. Issue a book")
    print("3. Add a book")
    print("4. Remove a book")
    print("5. Sort a book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nBooks available on the shelf:")

        for book in shelf:
            print("-", book)

    elif choice == "2":
        title = input("Enter the book title to issue: ")

        if title in shelf:
            shelf.remove(title)
            print("Book issued successfully:", title)
        else:
            print("Sorry! This book is not available.")

    elif choice == "3":
        title = input("Enter the book title to add: ")
        position = int(input("Enter position (0 for top, any other number for end): "))

        if position == 0:
            shelf.insert(0, title)
            print("Book added at the top of the shelf.")
        else:
            shelf.append(title)
            print("Book added at the end of the shelf.")

        print("\nUpdated bookshelf:")
        for book in shelf:
            print("-", book)

    elif choice == "4":
        if len(shelf) > 0:
            removed_book = shelf.pop()
            print("Removed book:", removed_book)
        else:
            print("Shelf is empty")
    elif choice == "5":
        print("\nBooks sorted from Z to A:")
        for book in sorted(shelf, reverse=True):
            print("-", book)

            shelf.sort()
            print("\nShelf rearranged from A to Z:")
            for book in shelf:
                print("-",book)
    elif choice == "6":
        print("Thank you for visiting the library!")
        break

    else:
        print("Invalid choice! Please try again.")