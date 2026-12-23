"""Program 017: Sum of First N Natural Numbers
Beginner-friendly Python practice program.
"""

n = int(input("Enter N: "))

total = 0
for number in range(1, n + 1):
    total += number

print("Sum:", total)
