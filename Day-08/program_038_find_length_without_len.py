"""Program 038: Find Length Without len
Beginner-friendly Python practice program.
"""

text = input("Enter text: ")
count = 0

for character in text:
    count += 1

print("Length:", count)
