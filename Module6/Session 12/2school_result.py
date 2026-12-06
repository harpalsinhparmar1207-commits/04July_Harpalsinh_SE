students = {
    "Purvang":(90,95,88,76),
    "Mahesh":(80,90,98,78),
    "Kishor":(90,88,79,88),
    "Haresh":(80,90,88,79)
}
def get_total(marks):
    total = 0
    for mark in marks:
        total += mark

    return total
def get_grade(percentage):
    if percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"
def get_result(marks):
    total = get_total(marks)
    percentage = (total/400)*100
    grade = get_grade(percentage)
    return total, percentage, grade

print("------- School Result -------")
print("Name\tTotal\tPercentage\tGrade")
print("--------------------------------")

for name, marks in students.items():
    total, percentage, grade = get_result(marks)
    print(name, "\t", total, "\t", percentage, "%\t", grade)