lower_limit = int(input("Enter the lower limit of the range: "))
upper_limit = int(input("Enter the upper limit of the range: "))

for number in range(lower_limit, upper_limit + 1):
    if number % 5 == 0 and number % 7 == 0:
        print(f"The number {number} is divisible by 5 and 7.")
        print("Ending search.")
        break
    elif number % 5 != 0:
        print(f"{number} is not divisible by five, skipping.")
    else:
        print(f"{number} is not divisible by seven, skipping.")
else:
    print("No suitable value was found in the range.")

print("Thank you for using the program.")
