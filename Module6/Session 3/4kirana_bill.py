# kirana_bill.py

# Get customer details
customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = int(input("Enter quantity bought: "))
price_per_unit = float(input("Enter price per unit: "))

# Calculate bill
amount = quantity * price_per_unit
gst = amount * 5 / 100
final_total = amount + gst

# Print formatted bill
print("\n\t\"Patel Kirana Store\"")
print("\t----------------------------")

print("\nCustomer Details:")
print("Customer:\t" + customer_name)
print("Item:\t\t" + item_name)
print("Quantity:\t" + str(quantity))

print("\nAmount Details:")
print("Item Amount:\t₹" + str(amount))
print("GST (5%):\t₹" + str(gst))
print("Final Total:\t₹" + str(final_total))
print("Whole Rupees:\t₹" + str(int(final_total)))

print("\t----------------------------")

s