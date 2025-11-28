values=[1,2,"hello",6,8]
values2=[]
#values2[0]="hello" you can not assign the values like this in empty list you have to use append to add in empty list
print(values)
print(values[0]) #1
print(values[-1]) #8
print(values[1:3]) #2,"hello"
values.insert(3,"world")
print(values)
values.append("end")
print(values)
values[2]="HELLO"
print(values)
del values[2]
print(values)

fruits =["apple", "banana", "cherry", "date", "elderberry"]
print(fruits[0])
#print("{}{}".format("First fruit:",fruits[0]))

del fruits

var={10:10,30:30,"ofevhfe":"vdyf"}
print(type(var))

