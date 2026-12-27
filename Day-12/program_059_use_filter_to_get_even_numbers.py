"""Program 059: Use filter to Get Even Numbers
Beginner-friendly Python practice program.
"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))

print("Even numbers:", even_numbers)
