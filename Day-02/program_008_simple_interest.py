"""Program 008: Simple Interest
Beginner-friendly Python practice program.
"""

principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual rate (%): "))
time = float(input("Enter time in years: "))

interest = (principal * rate * time) / 100
print("Simple interest:", interest)
