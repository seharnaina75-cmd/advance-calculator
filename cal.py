
import math

print("===== ADVANCED CALCULATOR =====")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Power (^)")
print("6. Square Root")
print("7. Percentage (%)")

choice = input("Enter your choice (1-7): ")

if choice == "1":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a + b)

elif choice == "2":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a - b)

elif choice == "3":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result =", a * b)

elif choice == "4":
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if b != 0:
        print("Result =", a / b)
    else:
        print("Cannot divide by zero!")

elif choice == "5":
    a = float(input("Enter number: "))
    b = float(input("Enter power: "))
    print("Result =", a ** b)

elif choice == "6":
    a = float(input("Enter number: "))
    print("Result =", math.sqrt(a))

elif choice == "7":
    a = float(input("Enter number: "))
    b = float(input("Enter percentage: "))
    print("Result =", a * b / 100)

else:
    print("Invalid Choice")
