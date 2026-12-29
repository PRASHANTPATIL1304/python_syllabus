"""Program 063: Create a Simple Calculator Function
Beginner-friendly Python practice program.
"""

def calculator(a, operator, b):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    return "Invalid operator"

x = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
y = float(input("Enter second number: "))
print("Result:", calculator(x, op, y))
