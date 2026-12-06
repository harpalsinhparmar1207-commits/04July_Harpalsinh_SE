total_tiffins = 0

while True:
    name = input("Enter customer name (or type 'stop' to finish): ")

    if name.lower() == "stop":
        break

    number = int(input("Enter number of tiffins: "))

    total_tiffins += number

print("Total tiffins ordered:", total_tiffins)