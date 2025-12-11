class Calculator:
    def __init__(self):
        self.num1 = int(input("Enter the First number: "))
        self.num2 = int(input("Enter the Second number: "))

    
    def add(self):
        r = self.num1 + self.num2
        result = f"The sum of {self.num1} and {self.num2} is {r}"
        print(result)

    def subtract(self):
        r = self.num1 - self.num2
        result = f"The subtract of {self.num1} and {self.num2} is {r}"
        print(result)

    
    def multiply(self):
        r = self.num1 * self.num2
        result = f"The multiply of {self.num1} and {self.num2} is {r}"
        print(result)


    def divide(self):
        r = self.num1 / self.num2
        result = f"The division of {self.num1} and {self.num2} is {r}"
        print(result)


if __name__ == '__main__':
    cal = Calculator()
    cal.add()
    cal.subtract()
    cal.multiply()
    cal.divide()