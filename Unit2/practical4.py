
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 2
# Question: 2.3
# Program: Fault-Tolerant Scientific Calculator & Logger

import math

history = []

class NegativeSqrtError(Exception):
    pass


def calculator():
    while True:
        print("\n--- SCIENTIFIC CALCULATOR ---")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Show History")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "11":
            print("Calculator Closed")
            break

        try:
            if choice in ["1", "2", "3", "4", "5"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == "1":
                    result = a + b
                    operation = "Addition"

                elif choice == "2":
                    result = a - b
                    operation = "Subtraction"

                elif choice == "3":
                    result = a * b
                    operation = "Multiplication"

                elif choice == "4":
                    result = a / b
                    operation = "Division"

                elif choice == "5":
                    result = math.pow(a, b)
                    operation = "Power"

            elif choice == "6":
                a = float(input("Enter number: "))

                if a < 0:
                    raise NegativeSqrtError("Negative number not allowed")

                result = math.sqrt(a)
                operation = "Square Root"

            elif choice == "7":
                a = float(input("Enter number: "))

                if a <= 0:
                    raise ValueError("Logarithm requires positive number")

                result = math.log(a)
                operation = "Logarithm"

            elif choice == "8":
                a = float(input("Enter angle in degrees: "))
                result = math.sin(math.radians(a))
                operation = "Sine"

            elif choice == "9":
                a = float(input("Enter angle in degrees: "))
                result = math.cos(math.radians(a))
                operation = "Cosine"

            elif choice == "10":
                print("\n--- CALCULATION HISTORY ---")
                for item in history:
                    print(item)
                continue

            else:
                print("Invalid Choice")
                continue

        except ValueError as e:
            print("Value Error:", e)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero")

        except OverflowError:
            print("Error: Number is too large")

        except NegativeSqrtError as e:
            print("Custom Error:", e)

        else:
            print("Result:", result)
            history.append(operation + " = " + str(result))

        finally:
            print("Calculation Attempt Completed")


calculator()
