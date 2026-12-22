# 4. Use comparison operator to find out whether ‘a’ given variable is greater than ‘b’ or not. Take a = 34 and b = 80
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
if a>b:
    print(f"{a} is greater than {b}")
elif a==b:
    print(f"{a} is equal to {b}")
else:
    print(f"{a} is not greater than {b}")
