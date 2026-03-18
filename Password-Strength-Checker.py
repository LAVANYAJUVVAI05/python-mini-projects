import re

# Ask user for password
password = input("Enter your password: ")

# Conditions
min_length = len(password) >= 8
has_number = re.search(r"\d", password)
has_upper = re.search(r"[A-Z]", password)
has_special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

# Check strength
if min_length and has_number and has_upper and has_special:
    print("Strong Password ✅")
else:
    print("Weak Password ❌")

# Optional: Show missing conditions
print("\nPassword Requirements:")
if not min_length:
    print("- Minimum 8 characters required")
if not has_number:
    print("- At least 1 number required")
if not has_upper:
    print("- At least 1 uppercase letter required")
if not has_special:
    print("- At least 1 special character required")