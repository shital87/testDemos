class BasicCalculator:


    def __init__(self,x,y):
        self.a=x
        self.b=y

    def Addition(self):
        return self.a + self.b

    def Subtraction(self):
        return self.a - self.b

    def Multiplication(self):
        return self.a * self.b

    def Division(self):
        return self.a / self.b


obj = BasicCalculator(10,5)
print("{}{}".format("Addition: 10 + 5 =", obj.Addition()))
print("{}{}".format("Subtraction: 10 - 5 =", obj.Subtraction()))
print("{}{}".format("Multiplication: 10 * 5 =", obj.Multiplication()))
print("{}{}".format("Division: 10 / 5 =", obj.Division()))

