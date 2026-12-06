
menu = [
    "Veg Sandwich",
    "Masala Dosa",
    "Pav Bhaji",
    "Cheese Pizza",
    "Veg Burger",
    "Chole Bhature",
    "Paneer Roll",
    "Manchurian"
]

count = 0

print("===== COLLEGE CANTEEN MENU =====")

for dish in menu:
    count = count + 1
    print(str(count) + ". " + dish)

prices = [
    65,100,120,90,90,85,50,40,
]
total = 0
costly_count = 0
for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("\nTotal Price of All Dishes: Rs."+str(total))
print("Number  of dishes above Rs.60",costly_count)

print("\n===== WEEKLY OFFER SLIP =====")

for day in range(1, 7):
    discount = 10 + (day - 1) * 5
    print("Day " + str(day) + ": ₹" + str(discount) + " off")