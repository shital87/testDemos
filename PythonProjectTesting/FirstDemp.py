# Here is the first program
print("Hello")
a=3
print(a)
str="prital"

print(str)
a,b,c,d=3,5,6,"great"

print(a,b,c,d)
# print(a,d+c) + not allowed for concatinating
print("{} {}".format("Value of a is",a))
print(type(a))
print(type(d))

greeting="Welcome To Python Programming"
#print(greeting)
print("{} {}".format(greeting,"Rahul!"))

age,height,favorite_color=25, 5.9, "blue"
print("{}{}{}{}{}".format("Age:",age,"|","Type:",type(age)))
print("{}{}{}{}{}".format("Height:",height,"|","Type:",type(height)))
print("{}{}{}{}{}".format("Favorite Color:",favorite_color,"|","Type:",type(favorite_color)))

# you can conctinate two strings using + operator


print(greeting+" "+favorite_color)