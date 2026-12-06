fee = 1200
rate = 5.5
gym_name = "Fitness Club"
is_open = True

workouts = ["Running", "Cycling", "Weight Training"]

trainer = {
    "name": "Amit",
    "age": 30
}

# Printing the data type of each variable
print("Fee type:", type(fee))
print("Rate type:", type(rate))
print("Gym Name type:", type(gym_name))
print("Open Flag type:", type(is_open))
print("Workouts type:", type(workouts))
print("Trainer type:", type(trainer))


fee_copy = fee

print("\nIDs Before Changing fee_copy:")
print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))

fee_copy = 1500


print("\nIDs After Changing fee_copy:")
print("ID of fee:", id(fee))
print("ID of fee_copy:", id(fee_copy))