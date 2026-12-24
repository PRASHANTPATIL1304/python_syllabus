"""Program 040: Find Smallest Element in a List
Beginner-friendly Python practice program.
"""

numbers = [12, 45, 7, 89, 23]
smallest = numbers[0]

for number in numbers:
    if number < smallest:
        smallest = number

print("List:", numbers)
print("Smallest:", smallest)
