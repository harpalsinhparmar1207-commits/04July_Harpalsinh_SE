board_name = "Welcome to Christ College Canteen"

vowel_count = 0
space_count = 0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

    if letter == " ":
        space_count = space_count + 1

print("\n===== BOARD NAME COUNT =====")
print("Canteen Board Name:", board_name)
print("Total Vowels:", vowel_count)
print("Total Spaces:", space_count)