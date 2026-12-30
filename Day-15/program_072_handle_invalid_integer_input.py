"""Program 072: Handle Invalid Integer Input
Beginner-friendly Python practice program.
"""

try:
    number = int(input("Enter an integer: "))
    print("You entered:", number)
except ValueError:
    print("Invalid input. Please enter an integer.")
