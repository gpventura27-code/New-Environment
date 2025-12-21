#Asked Copilot to refactor the password strength analyzer code for improvements in readability and maintainability.

import re

def check_password_strength(password):
    # Common weak passwords to avoid
    common_weak_passwords = {
        "password", "123456", "123456789", "qwerty", "abc123",
        "football", "letmein", "welcome", "monkey", "login"
    }

    
    # Check if password is in blocklist
    if any(weak in password.lower() for weak in common_weak_passwords): 
        print(f"\nPassword: {password}\nScore: 0/5\nStrength: Very Weak\nThis password contains a common word. Choose something more unique.")
        return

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
    
    return score, strength

if __name__ == "__main__":
    print("--- Password Strength Analyzer ---")
    user_input = input("Enter a password to test: ")
    check_password_strength(user_input)
