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
    
    #Start with score of 0
    score = 0
    feedback = []

    #Check length
    if len(password) >= 8:
        score += 1 
    else:
        feedback.append("Password should be at least 8 characters long.")

    #Check for uppercase letters
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("Password should contain at least one uppercase letter.")

    #Check for lowercase letters
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("Password should contain at least one lowercase letter.")

    #Check for digits
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("Password should contain at least one digit.")

    #Check for special characters
    if re.search(r'[!@#$%^&*()-+]', password):
        score += 1
    else:
        feedback.append("Password should contain at least one special character (!@#$%^&*()-+).")

    #Calculate Results
    print(f"\nPassword: {password}")
    print(f"Score: {score}/5")

    if score == 5:
        print("Strength: Strong")
    elif score >= 3:
        print("Strength: Moderate")
    else:
        print("Strength: Weak")

    #Print Specific advice if not perfect
    for tip in feedback:
        print(tip)

if __name__ == "__main__":
    print("--- Password Strength Analyzer ---")
    user_input = input("Enter a password to test: ")
    check_password_strength(user_input)