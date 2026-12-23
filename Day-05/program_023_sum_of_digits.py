"""Program 023: Sum of Digits
Beginner-friendly Python practice program.
"""

number = abs(int(input("Enter an integer: ")))
total = 0

while number > 0:
    total += number % 10
    number //= 10

print("Sum of digits:", total)
