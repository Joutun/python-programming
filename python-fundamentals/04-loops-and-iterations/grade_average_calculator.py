grades_sum = 0
course_count = 0

while True:
    grade = int(input("Enter a course grade between 1-5 (-1 to quit): "))
    if grade == -1:
        break
    if 1 <= grade <= 5:
        grades_sum += grade
        course_count += 1
    else:
        print("Invalid input. Only grades 1-5 are accepted (-1 to quit).")

if course_count > 0:
    average = round(grades_sum / course_count, 2)
    print(f"The average of the grades is {average}.")
else:
    print("No grades were entered.")

print("Thank you for using the program.")
