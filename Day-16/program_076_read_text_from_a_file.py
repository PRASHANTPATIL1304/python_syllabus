"""Program 076: Read Text from a File
Beginner-friendly Python practice program.
"""

with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()

print("File content:")
print(content)
