PI = 3.14

number = int(input("Enter a positive integer: "))
print(f"The number {number} multiplied by itself is {number ** 2}")

radius = int(input("Enter the radius of the circle as an integer: "))
circumference = 2 * radius * PI
circle_area = PI * radius ** 2
print(f"The radius of the circle is {radius}, circumference is {circumference} and area is {circle_area}.")

side1 = int(input("Enter the length of one side of the rectangle as an integer: "))
side2 = int(input("Enter the length of the other side of the rectangle as an integer: "))
perimeter = 2 * (side1 + side2)
rectangle_area = side1 * side2
print(f"The sides of the rectangle are {side1} and {side2}; perimeter is {perimeter}; and area is {rectangle_area}.")

print("Thank you for using the program.")
