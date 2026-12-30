first = int(input("Enter the first number: "))
second = int(input("Enter the second number: "))

print("The calculator can perform the following operations:")
print("1) Sum")
print("2) Difference")
print("3) Product")
print("4) Quotient")
print("5) Power")
print(f"The numbers you entered are {first} and {second}")

choice = int(input("Select operation (1-5): "))

if choice == 1:
    print(f"Sum {first} + {second} = {first + second}")
elif choice == 2:
    print(f"Difference {first} - {second} = {first - second}")
elif choice == 3:
    print(f"Product {first} * {second} = {first * second}")
elif choice == 4:
    if second == 0:
        print("Cannot divide by zero.")
    else:
        print(f"Quotient {first} / {second} = {round(first / second, 2)}")
elif choice == 5:
    print(f"Power {first} ** {second} = {first ** second}")
else:
    print("Operation not recognized.")

print("Thank you for using the program.")
