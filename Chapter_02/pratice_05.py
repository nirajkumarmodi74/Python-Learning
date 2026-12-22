# 5. Write a python program to find an average of two numbers entered by the user.5. Write a python program to find an average of two numbers entered by the user.
def average(num1, num2):
    return (num1 + num2) / 2        

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
avg = average(a, b)
print(f"The average of {a} and {b} is: {avg}")