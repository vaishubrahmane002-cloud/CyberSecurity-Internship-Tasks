import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password too short, use at least 8 characters")

    # Uppercase
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")

    # Lowercase
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")

    # Digit
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Add at least one number")

    # Special character
    if re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>/?\\|`~]', password):
        score += 1
    else:
        feedback.append("Add at least one special character")

    # Determine strength
    if score == 5:
        strength = "Strong 💪"
    elif score >= 3:
        strength = "Medium ⚡"
    else:
        strength = "Weak ❌"

    return strength, feedback

# User Input
password = input("Enter your password to check strength: ")
strength, feedback = check_password_strength(password)

print(f"\nPassword Strength: {strength}")
if feedback:
    print("Suggestions to improve:")
    for f in feedback:
        print(f"- {f}")