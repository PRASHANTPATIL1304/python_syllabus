"""Program 069: Polymorphism with Two Classes
Beginner-friendly Python practice program.
"""

class Cat:
    def sound(self):
        print("Meow")

class Dog:
    def sound(self):
        print("Bark")

for animal in (Cat(), Dog()):
    animal.sound()
