"""Program 014: Check Vowel or Consonant
Beginner-friendly Python practice program.
"""

character = input("Enter one alphabet: ").lower()

if len(character) == 1 and character.isalpha():
    if character in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Please enter a single alphabet")
