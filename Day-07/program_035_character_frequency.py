"""Program 035: Character Frequency
Beginner-friendly Python practice program.
"""

text = input("Enter text: ")
frequency = {}

for character in text:
    frequency[character] = frequency.get(character, 0) + 1

for character, count in frequency.items():
    print(repr(character), ":", count)
