"""Program 079: Copy Contents of a File
Beginner-friendly Python practice program.
"""

with open("sample.txt", "r", encoding="utf-8") as source:
    content = source.read()

with open("copy.txt", "w", encoding="utf-8") as destination:
    destination.write(content)

print("Content copied to copy.txt")
