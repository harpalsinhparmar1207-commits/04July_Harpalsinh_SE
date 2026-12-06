visitor_count = 0

print("===== COLLEGE FEST GATE =====")

visitor_name = input("Enter visitor name (type 'done' to finish): ")

while visitor_name != "done":
    visitor_count = visitor_count + 1

    visitor_name = input("Enter visitor name (type 'done' to finish): ")

print("\nTotal visitors entered:", visitor_count)