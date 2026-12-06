distace = float(input("Enter journey distance in km: "))
travel_class = input("Enter travel class (SL, 3A or 2A): ")
age = int(input("Enter passenger age: "))

# Validate distance and age
if distance <= 0:
    print("Error: Distance must be greater than 0 km.")

elif distance > 3000:
    print("Error: Distance cannot exceed 3000 km.")

elif age < 1 or age > 120:
    print("Error: Age must be between 1 and 120 years.")

# Calculate fare
elif travel_class == "SL":
    base_fare = distance * 0.80

    # Nested if for SL concession
    if age >= 60:
        concession = base_fare * 40 / 100

    elif age < 12:
        concession = base_fare * 50 / 100

    else:
        concession = 0

    final_fare = base_fare - concession

    print("\n--- Railway Fare Details ---")
    print("Travel Class:", travel_class)
    print("Passenger Age:", age)
    print("Base Fare: ₹" + str(base_fare))
    print("Concession Amount: ₹" + str(concession))
    print("Final Fare: ₹" + str(final_fare))
elif travel_class == "3A":
    base_fare = distance * 2.10
    concession = 0
    final_fare = base_fare

    print("\n--- Railway Fare Details ---")
    print("Travel Class:", travel_class)
    print("Passenger Age:", age)
    print("Base Fare: ₹" + str(base_fare))
    print("Concession Amount: ₹" + str(concession))
    print("Final Fare: ₹" + str(final_fare))
elif travel_class == "2A":
    base_fare = distance * 3.00
    concession = 0
    final_fare = base_fare

    print("\n--- Railway Fare Details ---")
    print("Travel Class:", travel_class)
    print("Passenger Age:", age)
    print("Base Fare: ₹" + str(base_fare))
    print("Concession Amount: ₹" + str(concession))
    print("Final Fare: ₹" + str(final_fare))
else:
    print("Error: Invalid travel class. Please enter SL, 3A or 2A.")