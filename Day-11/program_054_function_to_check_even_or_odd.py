"""Program 054: Function to Check Even or Odd
Beginner-friendly Python practice program.
"""

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

value = int(input("Enter a number: "))
print(check_even_odd(value))
