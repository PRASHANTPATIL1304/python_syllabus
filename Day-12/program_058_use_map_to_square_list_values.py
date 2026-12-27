"""Program 058: Use map to Square List Values
Beginner-friendly Python practice program.
"""

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda number: number ** 2, numbers))

print("Squares:", squares)
