
# School Results

# Dictionary of 5 fictional students with 4 subject marks each
students = {
    "Aarav": (85, 90, 78, 92),
    "Diya": (76, 88, 95, 80),
    "Rohan": (90, 82, 87, 91),
    "Meera": (95, 93, 89, 97),
    "Kabir": (70, 75, 80, 85)
}

# Function to calculate total marks
def get_total(marks):
    total = 0

    for mark in marks:
        total += mark

    return total


# Display student names and total marks
print("===== SCHOOL RESULTS =====")

for name, marks in students.items():
    total = get_total(marks)
    print(name + ": " + str(total))
