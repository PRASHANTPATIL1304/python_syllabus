"""Program 034: Check String Palindrome
Beginner-friendly Python practice program.
"""

text = input("Enter text: ").lower().replace(" ", "")

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
