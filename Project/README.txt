PASSWORD STRENGTH ANALYZER
==========================

DESCRIPTION:
A Python utility that evaluates password strength using regex pattern matching against security requirements: length, uppercase, lowercase, digits, and special characters.

FEATURES:
- Minimum 8 character length check
- Uppercase letter verification (A-Z)
- Lowercase letter verification (a-z)
- Digit verification (0-9)
- Special character check (!@#$%^&*()-+)
- Strength rating: Strong (5/5), Moderate (3-4/5), Weak (0-2/5)
- Actionable feedback for improvement

REQUIREMENTS:
- Python 3.x
- No external libraries (uses built-in 're' module)

HOW TO RUN:
1. Open terminal/command prompt
2. Run: python password_analyzer.py
3. Enter a password when prompted
4. View strength score and recommendations

EXAMPLE:
--------
Enter a password to test: MyPass123!

Password: MyPass123!
Score: 5/5
Strength: Strong