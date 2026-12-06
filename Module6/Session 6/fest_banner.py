rows = int(input("Enter number of rows (1-8): "))

if rows >= 1 and rows <= 8:


    print("\nRight-angled Triangle:")

    i = 1
    while i <= rows:
        j = 15
        while j <= i:
            print("*", end="")
            j += 1
        print()
        i += 1

    # Inverted star triangle
    print("\nInverted Triangle:")

    i = rows
    while i >= 1:
        j = 1
        while j <= i:
            print("*", end="")
            j += 1
        print()
        i -= 1

else:
    print("Please enter a number between 1 and 8.")