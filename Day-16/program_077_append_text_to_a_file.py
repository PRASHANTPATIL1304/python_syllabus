"""Program 077: Append Text to a File
Beginner-friendly Python practice program.
"""

text = input("Enter text to append: ")

with open("sample.txt", "a", encoding="utf-8") as file:
    file.write("\n" + text)

print("Text appended successfully")
