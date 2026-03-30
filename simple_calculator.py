print("Welcome to the simple calculator")

while True:
    print("\n Choose your choice below: ")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    operator = input("Enter your choice: ")

    if operator not in ["1", "2", "3", "4"]:
        print("Invalid choice. Try again")
        continue

    number1 = float(input("Enter your first number: "))
    number2 = float(input("Enter your second number: "))

    if operator == "1":
        result = number1 + number2
        print("The sum is: ", result)
    elif operator == "2":
        result = number1 - number2
        print("The difference is: ", result)
    elif operator == "3":
        result = number1 * number2
        print("The product is: ", result)
    elif operator == "4":
        if number2 == 0:
            print("Cannot divide by zero!")
            continue
        result = number1 / number2
        print("The Division is: ", result)

    again = input("Would you like to try again? (y/n): ")
    if again != 'y':
        print("Goodbye 👋")
        break
