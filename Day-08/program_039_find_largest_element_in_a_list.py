"""Program 039: Find Largest Element in a List
Beginner-friendly Python practice program.
"""

numbers = [12, 45, 7, 89, 23]
largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("List:", numbers)
print("Largest:", largest)
