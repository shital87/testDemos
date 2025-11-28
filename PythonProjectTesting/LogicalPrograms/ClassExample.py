class calculator:
    num1=100 # these variable can be called using self or classname, its a class variable but can also attached with object
    num2=200
    sum=0

    def __init__(self,num1,num2):
        print("I am called automatically")
        self.num1=num1
        self.num2=num2

    def getData(self,num3,num4):
        print("I am in side method")
        self.sum=num3+num4
        return self.sum

if __name__ == "__main__":
    obj=calculator(10,20)
    # obj.getData(20,30)



#print(obj.getData(20,30))
print(calculator.num1)
print(obj.num1)
#print(obj.sum)


