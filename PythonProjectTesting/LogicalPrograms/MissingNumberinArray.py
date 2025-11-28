arr=[1,2,3,4,6,7,8,9,10]
sumOfAll=0
sumOfActual=0
missingNum=0
n=len(arr)+2
print(n)
for i in range (0,11):
    sumOfAll=(n*(n-1))/2
    # sumOfAll=sumOfAll+i
print("sumOfAll=",sumOfAll)

for i in range(len(arr)):
    sumOfActual=sumOfActual+arr[i]
if(sumOfAll>sumOfActual):
    missingNum=sumOfAll-sumOfActual
print("missingNum=",missingNum)


