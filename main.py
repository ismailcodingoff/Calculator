import math
import random

print("Welcome to the Calculator!")
print("Your options are: Addition (A), Subtraction (S), Multiplication (M), Division (D), Page 2 (2)")

option = input("What do you want to do? ")

if option == "A":
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(num1 + num2)

elif option == "S":
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(num1 - num2)

elif option == "M":
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(num1 * num2)

elif option == "D":
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(num1 / num2)

elif option == "2":
    print("Page 2: Powers (P), Square Roots (SR), Modulus (M), Floor Division (FD), Page 3 (3)")
    options2 = input("Select an option: ")

    if options2 == "P":
        num1 = int(input("Base: "))
        num2 = int(input("Power: "))
        print(num1 ** num2)

    elif options2 == "SR":
        num1 = int(input("Enter number: "))
        print(math.sqrt(num1))

    elif options2 == "M":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print(num1 % num2)

    elif options2 == "FD":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        print(num1 // num2)

    elif options2 == "3":
        print("Page 3: Factorial (F), Percentage (P), Average (A), Even/Odd (EOC)")
        options3 = input("Select an option: ")

        if options3 == "F":
            num1 = int(input("Enter number: "))
            print(math.factorial(num1))

        elif options3 == "P":
            num1 = int(input("Enter percentage: "))
            num2 = int(input("Enter number: "))
            print((num1 / 100) * num2)

        elif options3 == "A":
            num1 = int(input("How many numbers? "))
            total = 0

            for i in range(num1):
                num2 = int(input("Enter number: "))
                total += num2

            print(total / num1)

        elif options3 == "EOC":
            num1 = int(input("Enter number: "))

            if num1 % 2 == 0:
                print("Even")
            else:
                print("Odd")

        else:
            print("Invalid option on Page 3")

    else:
        print("Invalid option on Page 2")


else:
    print("Invalid option on Page 1")
