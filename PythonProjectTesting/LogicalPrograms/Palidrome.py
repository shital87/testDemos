str="MADAM"
palidromeCheck=""
length=len(str)
for i in range(length):
    palidromeCheck=str[::-1]
if(str==palidromeCheck):
    print("String is palidrome")
else:
    print("String is not palidrome")