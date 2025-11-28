from LogicalPrograms.ClassExample import calculator

class Child(calculator):
    childnum=17
    def __init__(self):
        calculator.__init__(self,10,20)
    def childprint(self):
        return "I am in child class"

obj1=Child()
print(obj1.childnum)
print(obj1.childprint())
print(obj1.getData(3,4))

