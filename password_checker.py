"""
Kevin Amaya
IS 303 - A04

Password Checker
Evaluates password strength based on multiple criteria

Inputs:
- Password (string)

Processes:
- valid_password(password): check if password meets criteria(length, uppercase, lowercase, digit, special char)
- display_results(password, is_valid): display whether password is valid
- calculate_strength(password): evaluate password strength based on criteria met

Outputs:
- Message indicating if password is valid
- Password strength evaluation
"""
import re

def valid_password(prompt):
    while True:
        try:
            password = input(prompt)
            if len(password) == 0:
                raise ValueError("Password cannot be empty.")
            return password
        except ValueError as e:
            print(f"Invalid input: {e}")
def calculate_strength(password):
    strength = 0
    if len(password) >= 8:
        strength += 1
    if re.search(r'[A-Z]', password):
        strength += 1
    if re.search(r'[a-z]', password):
        strength += 1
    if re.search(r'[0-9]', password):
        strength += 1
    if re.search(r'[@$!%*?&]', password):
        strength += 1
    return strength

def strength_evaluation(strength, password):
    if len(password) > 15:
        return "Strong"
    elif strength <= 2:
        return "Weak"
    elif strength == 3 or strength == 4:
        return "Moderate"
    elif strength == 5:
        return "Strong"

def display_results(password, strength):
    strength_label = strength_evaluation(strength, password)
    print(f"Password: {password}")
    print(f"Strength: {strength_label}\n")
    if strength_label == "Weak":
        print("Your password is weak. You can be in greater danger of being hacked.")
    elif strength_label == "Moderate":
        print("Your password is moderate. Consider adding more complexity for better security.")
    elif strength_label == "Strong":
        print("Your password is strong. Good job on creating a secure password!")

def main():
    print("====Welcome to the Password Strength Checker!====\n")
    password = valid_password("Enter a password to evaluate: ")
    strength = calculate_strength(password)
    display_results(password, strength) 

if __name__ == "__main__": main()