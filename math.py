#try:
a=int(input("Enter a first number:"))
b=int(input("Enter a second number:"))
print(f"addition:{a+b}")
print(f"substraction:{a-b}")
except ValuError:
print("enter a valid numbers:")
