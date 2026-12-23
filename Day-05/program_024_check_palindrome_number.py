"""Program 024: Check Palindrome Number
Beginner-friendly Python practice program.
"""

number = input("Enter a number: ")

if number == number[::-1]:
    print("Palindrome number")
else:
    print("Not a palindrome number")
