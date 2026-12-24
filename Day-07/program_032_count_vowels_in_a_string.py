"""Program 032: Count Vowels in a String
Beginner-friendly Python practice program.
"""

text = input("Enter a string: ").lower()
count = 0

for character in text:
    if character in "aeiou":
        count += 1

print("Vowel count:", count)
