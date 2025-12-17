class User:
    def __init__(self):
        self.a = int(input('Enter the first number: '))
        self.sign = input('Enter the sign: ')
        self.b = int(input('Enter the second number: '))
    
    def find_a_b(self):
        if self.sign not in '+-*/':
            raise ValueError
        a = self.a
        b = self.b
        sign = self.sign
        return a, b, sign
        

def minus(a,b):
    return a - b

def plus(a,b):
    return a + b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        raise ZeroDivisionError('ZeroDivisionError')
    return a / b

class Calculator:
    def __init__(self, calculation):
        self.calculation = calculation

    def start(self,a,b):
        return self.calculation(a,b)  
    
u = User()
u.find_a_b()

strategy = {
    '+' : plus,
    '-' : minus,
    '*' : multiply,
    '/' : divide
}
c = Calculator(strategy[u.sign])
result = c.start(u.a,u.b)
print(result)