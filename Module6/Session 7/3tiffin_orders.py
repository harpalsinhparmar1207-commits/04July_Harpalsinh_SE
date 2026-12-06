total_tiffins=0
total_bill=0

while True:

    name = input("Enter customer name (or type stop to finish): ")
    if name.lower() == "stop":
        break
    
    number = int(input("Enter number of tiffins: "))
    print("Choose a tiffin plan:")
    print("1. Regular - Rs.60")
    print("2. Jain - Rs.70")
    print("3. Special - Rs.90")

    plan = int(input("Enter plan number:"))
    if plan == 1:
        price = 60
    elif plan == 2:
        price = 70
    elif plan == 3:
        price = 90
    else:
        print("Invalid plan number! Order not counted.")
        continue
        
    bill = number*price
    total_tiffins += number
    total_bill += bill

    print("Customer:",name)
    print("Order bill:",bill)

    if total_tiffins >= 20:
        print("Kitchen full")
        break

print("\nTotal tiffins ordered: ",total_tiffins)
print("Total bill: Rs.",total_bill)
