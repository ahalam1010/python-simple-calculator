print("Welcome to the simple calculator")

print("Choose your choice below: ")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

operator = input("Enter your choice: ")
if operator == "1":
    number1 = int(input("Enter your first number: "))
    number2 = int(input("Enter your second number: "))
    sum = number1 + number2
    print("The sum is: ", sum)
elif operator == "2":
    number1 = int(input("Enter your first number: "))
    number2 = int(input("Enter your second number: "))
    difference = number1 - number2
    print("The difference is: ", difference)
elif operator == "3":
    number1 = int(input("Enter your first number: "))
    number2 = int(input("Enter your second number: "))
    product = number1 * number2
    print("The product is: ", product)
elif operator == "4":
    number1 = int(input("Enter your first number: "))
    number2 = int(input("Enter your second number: "))
    division = number1 / number2
    print("The division is: ", division)
else:
    print("Wrong input")
    quit()
