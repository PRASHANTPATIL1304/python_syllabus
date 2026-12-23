"""Program 022: Count Digits in a Number
Beginner-friendly Python practice program.
"""

number = abs(int(input("Enter an integer: ")))

if number == 0:
    count = 1
else:
    count = 0
    while number > 0:
        count += 1
        number //= 10

print("Number of digits:", count)
