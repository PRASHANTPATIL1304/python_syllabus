"""Program 070: Static Method Example
Beginner-friendly Python practice program.
"""

class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print("Sum:", Calculator.add(10, 20))
