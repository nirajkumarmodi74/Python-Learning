# 3. Write a program to detect double space in a string.
word = input("Enter a string: ")
print("Double space occurs in the string or not:",word.find("  ") != -1)
# 4. Replace the double space from problem 3 with single spaces.
word = word.replace("  "," ")
print("String after replacing double space with single space:",word)