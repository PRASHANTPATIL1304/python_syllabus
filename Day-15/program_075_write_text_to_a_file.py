"""Program 075: Write Text to a File
Beginner-friendly Python practice program.
"""

text = input("Enter text to save: ")

with open("sample.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("Text saved to sample.txt")
