"""Program 047: Second Largest Unique Number
Beginner-friendly Python practice program.
"""

numbers = [10, 20, 20, 8, 15, 10]
unique_numbers = sorted(set(numbers))

if len(unique_numbers) >= 2:
    print("Second largest:", unique_numbers[-2])
else:
    print("A second largest value does not exist")
