"""Program 052: Count Word Frequency Using Dictionary
Beginner-friendly Python practice program.
"""

sentence = input("Enter a sentence: ").lower()
frequency = {}

for word in sentence.split():
    frequency[word] = frequency.get(word, 0) + 1

print("Word frequency:", frequency)
