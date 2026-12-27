"""Program 060: Recursive Factorial
Beginner-friendly Python practice program.
"""

def factorial(number):
    if number < 0:
        raise ValueError("Number must be non-negative")
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)

n = int(input("Enter a non-negative integer: "))
print("Factorial:", factorial(n))
