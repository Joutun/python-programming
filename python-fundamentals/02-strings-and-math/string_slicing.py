long_word = input("Enter a long word: ")
print("The first five letters of your word are" , long_word[0:5])
print("The last five letters are" , long_word[-5:])
print("Letters 2, 3, 4 and 5 are " + long_word[1:5])

print()

print("Different method of text formatting")
print(f"The first five letters of your word are {long_word[:5]}")
print(f"The last five letters are {long_word[-5:]}")
print(f"Letters 2, 3, 4 and 5 are {long_word[1:5]}\n")

print()

print("Every second letter starting from the second letter: "+ long_word[1::2], end = "\n\n")
print("You entered the word '" + long_word + "', which backwards is '" + long_word[::-1] + "'.", end = "\n\n")

start = input("Enter starting index: ")
end = input("Enter ending index: ")
step = input("Enter step: ")
start = int(start)
end = int(end)
step = int(step)
print("With your settings the word",long_word,"prints like this:",long_word[start:end:step])

print()

print("The word was " + str(len(long_word)) + " characters long.")
print("Thank you for using the program.")
