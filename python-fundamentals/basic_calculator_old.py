first = int(input("Enter the first number: "))
second = int(input("Enter the second number: "))

print("The calculator can perform the following operations:")
print("1) Sum")
print("2) Difference")
print("3) Product")
print("4) Quotient")
print("5) Power")
print("The numbers you entered are",first,"and",second)

UserInput = input("Select operation (1-5): ")
Choice = int(UserInput)

if(Choice ==1):
    print("Sum",first,"+",second,"=",first+second)
elif(Choice ==2):
    print("Difference",first,"-",second,"=",first-second)
elif(Choice ==3):
    print("Product",first,"*",second,"=",first*second)
elif(Choice ==4):
    if(second == 0):
        print("Cannot divide by zero.")
    else:
        print("Quotient",first,"/",second,"=",round(first/second,2))
elif(Choice ==5):
    print("Power",first,"**",second,"=",first**second)
else:
    print("Operation not recognized.")
print("Thank you for using the program.")
