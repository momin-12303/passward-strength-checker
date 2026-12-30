def check_password(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if any(character.isupper() for character in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if any(character.islower() for character in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if any(character.isdigit() for character in password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    special_characters = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"
    if any(character in special_characters for character in password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback


def main():
    print("Password Strength Checker")
    print("-" * 25)
    password = input("Enter a password to check: ")

    strength, feedback = check_password(password)
    print(f"\nStrength: {strength}")

    if feedback:
        print("Suggestions:")
        for suggestion in feedback:
            print(f"- {suggestion}")
    else:
        print("This password meets all the basic checks.")


if __name__ == "__main__":
    main()
