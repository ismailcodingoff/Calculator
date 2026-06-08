import math
import random

print("Welcome to the Calculator!")
print("Your options are: Addition (A), Subtraction (S), Multiplication (M), Division (D)")
option = input("What do you want to do, if you want more math functions please go to page 2!(2)")
if option == "A":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        finResult = num1 + num2
        print(finResult)
elif option == "S":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        finResult = num1 - num2
        print(finResult)
elif option == "M":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        finResult = num1 * num2
        print(finResult)
elif option == "D":
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        finResult = num1 / num2
        print(finResult)
elif option == "2":
        print("Your options for page 2 are: Powers (P), Square Roots (SR), Modulus(M), Floor Division(FD)")
        options2 = input("What option would you like to select? for page 3 enter 3")
        if options2 == "P":
                num1 = int(input("Enter first number: "))
                num2 = int(input("Enter second number: "))
                finResult = num1 ** num2
                print(finResult)
        elif options2 == "SR":
                num1 = int(input("Enter a number: "))
                finResult = math.sqrt(num1)
                print(finResult)
        elif options2 == "M":
                num1 = int(input("Enter first number: "))
                num2 = int(input("Enter second number: "))
                finResult = num1  % num2
                print(finResult)
        elif options2 == "FD":
                num1 = int(input("Enter first number: "))
                num2 = int(input("Enter second number: "))
                finResult = num1 // num2
                print(finResult)
        elif options2 == "3":
                print("Your options for page 3 are: Factorial(F), Percentage(P), Average(A), Even/Odd Checker(EOC)")
                options3 = input("What option would you like to select?")
                if options3 == "P":
                        num1 = int(input("Enter first number (percentage): "))
                        num2 = int(input("Enter second number: "))
                        pCalc = num1 / 100
                        finResult = num2 * pCalc
                        print(finResult)
                if options3 == "A":
                        num1 = int(input("Enter how many numbers you would like to add: "))
                        x = 0
                        num2 = 0
                        for i in range(0, num1):
                                num2 = int(input("Enter another number: "))
                                x = num2 + x
                        finResult = x / num1
                        print(finResult)
                if options3 == "EOC":
                        num1 = int(input("Enter your number: "))
                        if num1 % 2 == 0:
                                print("this number is even.")
                        elif num1 % 2 != 0:
                                print("This number is odd.")
                elif options3 == "F":
                        num1 = int(input("Enter your number: "))
                        finResult = math.factorial(num1)
                        print(finResult)
                





