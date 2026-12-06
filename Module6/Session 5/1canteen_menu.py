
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