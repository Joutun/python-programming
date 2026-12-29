integer = input("Enter a positive integer: ")

integer = int(integer)
print("The number",integer,"multiplied by itself is",integer*integer)

radius = input("Enter the radius of the circle as an integer: ")
radius = int(radius)
pi = 3.14
print("The radius of the circle is "+str(radius)+", circumference is",2*radius*pi,"and area is "+str(pi*radius**2)+".")

side1 = input("Enter the length of one side of the rectangle as an integer: ")
side2 = input("Enter the length of the other side of the rectangle as an integer: ")
side1 = int(side1)
side2 = int(side2)
print("The sides of the rectangle are",side1,"and",side2, end=";")
print(" perimeter is", 2*side1+2*side2, end =";")
print(" and area is "+str(side2*side1)+".")

print("Thank you for using the program.")
