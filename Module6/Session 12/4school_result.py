from functools import reduce

# Dictionary of 5 students with 4 subject marks each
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

# Function to calculate grade
def get_grade(percentage):
    if percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"

# Function to calculate total, percentage and grade
def get_result(marks):
    total = get_total(marks)
    percentage = (total / 400) * 100
    grade = get_grade(percentage)

    return total, percentage, grade

# Display student reports
print("========== SCHOOL RESULTS ==========")
print("Name\tTotal\tPercentage\tGrade")
print("------------------------------------")

for name, marks in students.items():
    total, percentage, grade = get_result(marks)
    print(name, "\t", total, "\t", percentage, "%\t", grade)

# Select one student
selected_student = "Kabir"
original_marks = students[selected_student]

# Add 5 grace marks using map() and lambda
grace_marks = list(map(lambda x: min(x + 5, 100), original_marks))

print("\n===== GRACE MARKS =====")
print("Student:", selected_student)
print("Original Marks:", original_marks)
print("Marks After Grace:", grace_marks)


# Filter original marks below 40
failed_marks = list(filter(lambda x: x < 40, original_marks))

print("\n===== MARKS BELOW 40 =====")
print("Original Marks:", original_marks)
print("Marks Below 40:", failed_marks)

# Build a list of all student totals
totals = []

for marks in students.values():
    totals.append(get_total(marks))

# Find the highest total using reduce()
highest_total = reduce(lambda a, b: a if a > b else b, totals)

print("\n===== TOPPER DETAILS =====")
print("Highest Total:", highest_total)

# Find the topper's name by looping through students
for name, marks in students.items():
    if get_total(marks) == highest_total:
        print("Topper:", name)
