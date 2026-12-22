# 2. Write a python program to find remainder when a number is divided by z.
z = int(input("Enter the number to find remainder: "))
val = int(input("Enter the number to divide by: "))
remainder = z % val 
print(f"The remainder when {z} is divided by {val} is: {remainder}")