
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 1
# Question Number: 1.1

import math

while True:
    print("\n--- NUMBER THEORY MENU ---")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid input! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter a positive number: "))

        if n <= 0:
            print("Enter a positive number.")
            continue

        if n > 1 and all(n % i != 0 for i in range(2, int(math.sqrt(n)) + 1)):
            print("Prime Number")
        else:
            print("Not a Prime Number")

        factors = []
        temp = n
        d = 2

        while temp > 1:
            while temp % d == 0:
                factors.append(d)
                temp //= d
            d += 1

        print("Prime Factors:", factors)

    elif choice == 2:
        n = int(input("Enter a number: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        s = str(n)

        total = sum(int(x) ** len(s) for x in s)

        if total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        if s == s[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)

        if gcd != 0:
            lcm = abs(a * b) // gcd
        else:
            lcm = 0

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program Exited.")
        break

    else:
        print("Invalid choice!")
