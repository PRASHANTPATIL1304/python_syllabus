"""Program 018: Multiplication Table
Beginner-friendly Python practice program.
"""

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
