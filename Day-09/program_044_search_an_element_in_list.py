"""Program 044: Search an Element in List
Beginner-friendly Python practice program.
"""

numbers = [10, 20, 30, 40, 50]
target = int(input("Enter number to search: "))

if target in numbers:
    print("Element found at index", numbers.index(target))
else:
    print("Element not found")
