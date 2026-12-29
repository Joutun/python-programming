print("This program calculates the average of 3 numbers you enter.")
first = int(input("Enter a number between 0 and 10: "))
second = int(input("Enter a second number between 0 and 10: "))
third = int(input("Enter a third number between 0 and 10: "))

total = first + second + third
average = total / 3

print(f"\nThe sum of the numbers you entered is {total}.")
print(f"The average of the numbers you entered is {average}.")
print(f"The average as an integer is {int(average)}.")
print(f"The average rounded to 3 decimal places is {average:.3f}.")
print("Thank you for using the program.")
