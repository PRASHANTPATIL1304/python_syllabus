"""Program 073: Use Finally Block
Beginner-friendly Python practice program.
"""

try:
    number = int(input("Enter a number: "))
    print("Square:", number ** 2)
except ValueError:
    print("Please enter a valid integer")
finally:
    print("Program execution completed")
