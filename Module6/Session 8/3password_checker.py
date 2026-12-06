text=input("Enter a password: ")
print("Length of string:",len(text))
print("First character:",text[0])
print("Last character:",text[0])
print("Password in backwards:",text[::-1])
#Initialize counters
digits = 0
uppercase = 0
lowercase = 0
special = 0

#Count different character types
for ch in text:
    if ch.isdigit():
        digits += 1
    
    elif ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1
    
    else:
        special += 1
print("\nPassword Analysis:")
print("Digits:",digits)
print("Uppercase letters:",uppercase)
print("Lowercase letters:",lowercase)
print("Special characters:",special)

#Calculate password strength
length = len(text)
letters = uppercase + lowercase

if length >= 8 and digits >= 1 and uppercase >= 1 and lowercase >= 1 and special >= 1:
    strength = "Strong"
elif length >= 6 and digits >= 1 and letters >= 1:
    strength = "Medium"
else:
    strength = "Weak"
print("Password Strength:", strength)

if len(text) > 4:
    masked_password = text[:2] + "*" * (len(text) - 4) + text[-2:]
else:
    masked_password = text

print("Masked Password:", masked_password)