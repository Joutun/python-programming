def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


first = None
second = None

while True:
    print("\nThis calculator can perform the following operations:")
    print("1) Enter numbers")
    print("2) Sum")
    print("3) Difference")
    print("4) Product")
    print("5) Quotient")
    print("6) Power")
    print("0) Quit")

    choice = get_int("Select operation (0-6): ")

    if choice == 0:
        print("Quitting")
        print("Thank you for using the program.")
        break
    elif choice == 1:
        first = get_int("Enter the first number: ")
        second = get_int("Enter the second number: ")
        print(f"You entered the numbers {first} and {second}")
    elif choice in (2, 3, 4, 5, 6):
        if first is None or second is None:
            print("Please enter the numbers first (option 1).")
        elif choice == 2:
            print(f"Sum {first} + {second} = {first + second}")
        elif choice == 3:
            print(f"Difference {first} - {second} = {first - second}")
        elif choice == 4:
            print(f"Product {first} * {second} = {first * second}")
        elif choice == 5:
            if second == 0:
                print("Cannot divide by zero.")
            else:
                print(f"Quotient {first} / {second} = {round(first / second, 2)}")
        elif choice == 6:
            print(f"Power {first} ** {second} = {first ** second}")
    else:
        print("Unknown choice, please try again.")
