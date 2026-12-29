"""Program 062: Generator for Number Sequence
Beginner-friendly Python practice program.
"""

def number_generator(limit):
    for number in range(1, limit + 1):
        yield number

n = int(input("Enter limit: "))
for value in number_generator(n):
    print(value)
