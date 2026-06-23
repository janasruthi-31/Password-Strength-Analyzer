import re

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        score += 1

    if score == 5:
        strength = "Very Strong"
    elif score == 4:
        strength = "Strong"
    elif score == 3:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, score


password = input("Enter your password: ")

strength, score = check_password_strength(password)

print("\n----- Password Analysis -----")
print("Password Strength:", strength)
percentage = (score / 5) * 100

print("Score:", score, "/ 5")
print("Security Percentage:", percentage, "%")

print("\nSuggestions:")

if len(password) < 8:
    print("- Use at least 8 characters")

if not re.search(r"[A-Z]", password):
    print("- Add at least one uppercase letter")

if not re.search(r"[a-z]", password):
    print("- Add at least one lowercase letter")

if not re.search(r"\d", password):
    print("- Add at least one number")

if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
    print("- Add at least one special character")

if score == 5:
    print("- Excellent password!")