"""Program 028: Check Armstrong Number
Beginner-friendly Python practice program.
"""

number = int(input("Enter a non-negative integer: "))
digits = str(number)
power = len(digits)
total = sum(int(digit) ** power for digit in digits)

if number == total:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
