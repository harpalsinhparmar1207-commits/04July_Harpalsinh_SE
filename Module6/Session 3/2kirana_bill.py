
customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")


quantity = int(input("Enter quantity bought: "))
price_per_unit = float(input("Enter price per unit: "))


amount = quantity * price_per_unit
gst = amount * 5 / 100
final_total = amount + gst

print("\nCustomer: " + customer_name)
print("Item: " + item_name)
print("Quantity: " + str(quantity))

print("Item Amount: ₹" + str(amount))
print("GST (5%): ₹" + str(gst))
print("Final Total: ₹" + str(final_total))