# Simple Calculator class exercise: add(), subtract(), multiply() and divide()


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    # Division by zero is out of scope for this exercise
    def divide(self, a, b):
        return a / b


if __name__ == '__main__':
    calculator = Calculator()
    print(calculator.add(10, 5))       # 15
    print(calculator.subtract(10, 5))  # 5
    print(calculator.multiply(10, 5))  # 50
    print(calculator.divide(10, 5))    # 2.0
