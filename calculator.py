class Calculator:
    def __init__(self):
        self.result = 0

    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

    def multiply(self, x, y):
        return x * y

    def divide(self, x, y):
        if y != 0:
            return x / y
        else:
            return "Error: Division by zero"


calc = Calculator()

print("What operation would you like to perform?")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = input("Enter choice(1/2/3/4): ")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
if choice == '1':
    print(calc.add(num1, num2))
elif choice == '2':
    print(calc.subtract(num1, num2))
elif choice == '3':
    print(calc.multiply(num1, num2))
elif choice == '4':
    print(calc.divide(num1, num2))

else:
    print("Invalid input")
