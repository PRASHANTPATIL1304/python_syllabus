"""Program 030: Print Number Triangle
Beginner-friendly Python practice program.
"""

rows = int(input("Enter number of rows: "))

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
