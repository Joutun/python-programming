def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def calculate_sum(first, second):
    return f"Sum {first} + {second} = {first + second}"


def calculate_quotient(first, second):
    if second == 0:
        return "Cannot divide by zero."
    return f"Quotient {first} / {second} = {round(first / second, 2)}"


def show_menu():
    print("\nThis calculator can perform the following operations:")
    print("1) Enter numbers")
    print("2) Sum")
    print("3) Quotient")
    print("0) Quit")
    return get_int("Select operation (0-3): ")


def main():
    first = None
    second = None

    while True:
        choice = show_menu()

        if choice == 0:
            print("Quitting")
            print("Thank you for using the program.")
            break
        elif choice == 1:
            first = get_int("Enter the first number: ")
            second = get_int("Enter the second number: ")
            print(f"You entered the numbers {first} and {second}")
        elif choice in (2, 3):
            if first is None or second is None:
                print("Please enter the numbers first (option 1).")
            elif choice == 2:
                print(calculate_sum(first, second))
            elif choice == 3:
                print(calculate_quotient(first, second))
        else:
            print("Unknown choice, please try again.")


if __name__ == "__main__":
    main()
