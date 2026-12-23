"""Program 020: Print Even Numbers in a Range
Beginner-friendly Python practice program.
"""

start = int(input("Enter start: "))
end = int(input("Enter end: "))

for number in range(start, end + 1):
    if number % 2 == 0:
        print(number)
