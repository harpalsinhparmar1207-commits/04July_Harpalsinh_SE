# Get passenger details
travel_class = input("Enter travel class (SL, 3A or 2A): ")
distance = float(input("Enter journey distance in km: "))
age = int(input("Enter passenger age: "))

# Validate distance and age
if distance <= 0:
    print("Error: Distance must be greater than 0 km.")

elif distance > 3000:
    print("Error: Distance cannot exceed 3000 km.")

elif age < 1 or age > 120:
    print("Error: Age must be between 1 and 120 years.")

# Calculate fare for Sleeper Class
elif travel_class == "SL":
    base_fare = distance * 0.80

    if age >= 60:
        concession = base_fare * 40 / 100

    elif age < 12:
        concession = base_fare * 50 / 100

    else:
        concession = 0

    final_fare = base_fare - concession

    # Print ticket
    print("\n========== RAILWAY TICKET ==========")
    print("Travel Class:       " + travel_class)
    print("Distance:           " + str(distance) + " km")
    print("Passenger Age:      " + str(age))
    print("------------------------------------")
    print("Base Fare:          ₹" + str(base_fare))
    print("Concession:         ₹" + str(concession))
    print("Final Fare:         ₹" + str(final_fare))
    print("====================================")

# Calculate fare for 3A
elif travel_class == "3A":
    base_fare = distance * 2.10
    concession = 0
    final_fare = base_fare

    print("\n========== RAILWAY TICKET ==========")
    print("Travel Class:       " + travel_class)
    print("Distance:           " + str(distance) + " km")
    print("Passenger Age:      " + str(age))
    print("------------------------------------")
    print("Base Fare:          ₹" + str(base_fare))
    print("Concession:         ₹" + str(concession))
    print("Final Fare:         ₹" + str(final_fare))
    print("====================================")

# Calculate fare for 2A
elif travel_class == "2A":
    base_fare = distance * 3.00
    concession = 0
    final_fare = base_fare

    print("\n========== RAILWAY TICKET ==========")
    print("Travel Class:       " + travel_class)
    print("Distance:           " + str(distance) + " km")
    print("Passenger Age:      " + str(age))
    print("------------------------------------")
    print("Base Fare:          ₹" + str(base_fare))
    print("Concession:         ₹" + str(concession))
    print("Final Fare:         ₹" + str(final_fare))
    print("====================================")

else:
    print("Error: Invalid travel class. Please enter SL, 3A or 2A.")
