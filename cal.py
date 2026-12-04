while True:
    print("\n===== ADVANCED CALCULATOR =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (**)")
    print("6. Modulus (%)")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "7":
        print("Thank you for using Calculator!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid Choice! Please try again.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = num1 + num2
            print("Addition =", result)

        elif choice == "2":
            result = num1 - num2
            print("Subtraction =", result)

        elif choice == "3":
            result = num1 * num2
            print("Multiplication =", result)

        elif choice == "4":
            if num2 == 0:
                print("Error! Cannot divide by zero.")
            else:
                result = num1 / num2
                print("Division =", result)

        elif choice == "5":
            result = num1 ** num2
            print("Power =", result)

        elif choice == "6":
            result = num1 % num2
            print("Modulus =", result)

    except ValueError:
        print("Invalid Input! Please enter numbers only.")