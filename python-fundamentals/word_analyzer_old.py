word1 = input("Enter word 1: ")
word2 = input("Enter word 2: ")

if(word1<word2):
    print("'"+word1+"' comes before '"+word2+"' alphabetically.")
elif(word1>word2):
    print("'"+word2+"' comes before '"+word1+"' alphabetically.")
else:
    print("The words are the same.")

found1 = False
found2 = False

for i in range(0, len(word1)):
    if(word1[i] == 'z'):
        found1 = True
        print("The letter 'z' was found in word 1.")
        break


for i in range(0, len(word2)):
    if(word2[i] == 'z'):
        found2 = True
        print("The letter 'z' was found in word 2.")
        break

if(found1 == False and found2 == False):
    print("The letter 'z' was not found in either word.")

test_word = input("Enter a word to test: ")
reversed_word = test_word[::-1]

if(test_word == reversed_word):
    print("The word '"+test_word+"' is a palindrome.")
else:
    print("The word is not a palindrome.")
    print("Backwards it is '"+reversed_word+"' and forwards '"+test_word+"'.")
print("Thank you for using the program.")
