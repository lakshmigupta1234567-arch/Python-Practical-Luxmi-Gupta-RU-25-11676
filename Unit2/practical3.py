
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 2
# Question: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

operations = 0

# Recursive Fibonacci
def fibonacci(n):
    global operations
    operations += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    global operations
    operations += 1

    if n <= 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def list_sum(numbers):
    global operations
    operations += 1

    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low=0, high=None):
    global operations
    operations += 1

    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)


# Default and keyword arguments
def greet(name, message="Welcome to Python"):
    print(message, name)


# Data transformation pipeline
def data_pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: x * 0.90, squared))

    print("Clean Numbers:", clean)
    print("Even Numbers:", evens)
    print("Squared Values:", squared)
    print("After 10% Discount:", discounted)


# Main Menu
while True:
    print("\n--- FUNCTIONAL DATA PIPELINE ---")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation Pipeline")
    print("7. Total Operations")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter number of terms: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()

    elif choice == 2:
        n = int(input("Enter a number: "))
        if n < 0:
            print("Factorial is not defined for negative numbers")
        else:
            print("Factorial:", factorial(n))

    elif choice == 3:
        numbers = list(map(int, input("Enter numbers separated by space: ").split()))
        print("List Sum:", list_sum(numbers))

    elif choice == 4:
        numbers = list(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Enter number to search: "))
        result = binary_search(numbers, target)

        if result == -1:
            print("Element not found")
        else:
            print("Element found at index:", result)

    elif choice == 5:
        greet("Luxmi")
        greet(name="Luxmi", message="Hello")

    elif choice == 6:
        numbers = list(map(int, input("Enter numbers: ").split()))
        data_pipeline(numbers)

    elif choice == 7:
        print("Total Operations Executed:", operations)

    elif choice == 8:
        print("Program Ended")
        break

    else:
        print("Invalid Choice")
