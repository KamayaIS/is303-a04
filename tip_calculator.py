"""
Kevin Amaya
IS 303 - A04

Tip Calculator
This program calculates a tip and splits the bill among a group.

Inputs:
- Bill amount (float)
- Tip percentage (int)
- Number of people splitting (int)

Processes:
- valid_float(bill): use try/except to validate that the bill amount is a float
- valid_int(minimum): keep asking for input until a valid int is entered above min
- def calculation of tip
- def calc of split
- display summary of bill, tip, total, and per-person cost

Outputs:
- Bill amount, tip amount, total, and per-person cost formatted to 2 decimal places
'''
"""
import math
def valid_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def valid_int(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
            else:
                print(f"Please enter a number greater than or equal to {minimum}: ")
        except ValueError:
            print("Invalid input. Please enter a valid integer: ")

def calculation_tip(bill, tip_percent = 20):
    tip = bill * (tip_percent / 100)
    return tip
def calculation_split(total, people):
    tip_person = math.ceil((total/people))
    return tip_person

def bill_summary(bill, tip, total, per_person):
    print(f"Bill Amount: ${bill:.2f}")
    print(f"Tip Amount: ${tip:.2f}")
    print(f"Total Amount: ${total:.2f}")
    print(f"Amount per Person: ${per_person:.2f}")

def main():
    bill = valid_float("Enter the bill amount: ")
    tip_percent = valid_int("Enter the tip percentage (default is 20%): ", 0)
    tip = calculation_tip(bill, tip_percent)
    total = bill + tip

    people = valid_int("Enter the number of people splitting the bill: ", 1)
    per_person = calculation_split(total, people)
    bill_summary(bill, tip, total, per_person)

if __name__ == "__main__":    main()
    