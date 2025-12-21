#Asked Copilot to refactor the password strength analyzer code for improvements in readability and maintainability.

import re

def check_password_strength(password):
    checks = [
        (len(password) >= 8, "Password should be at least 8 characters long."),
        (re.search(r'[A-Z]', password), "Password should contain at least one uppercase letter."),
        (re.search(r'[a-z]', password), "Password should contain at least one lowercase letter."),
        (re.search(r'\d', password), "Password should contain at least one digit."),
        (re.search(r'[!@#$%^&*()-+]', password), "Password should contain at least one special character (!@#$%^&*()-+).")
    ]
    
    score = sum(1 for passed, _ in checks if passed)
    feedback = [msg for passed, msg in checks if not passed]
    
    print(f"\nPassword: {password}\nScore: {score}/5")
    strength = "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak"
    print(f"Strength: {strength}")
    
    for tip in feedback:
        print(tip)

if __name__ == "__main__":
    print("--- Password Strength Analyzer ---")
    user_input = input("Enter a password to test: ")
    check_password_strength(user_input)
