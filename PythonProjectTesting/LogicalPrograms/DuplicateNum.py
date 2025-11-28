a=[1,2,3,4,5]
rep=5
count=0
for i in range(len(a)):
    if a[i]==rep:
        count=count+1
if(count>=2):
    print("Repeated")
else:
    print("Not Repeated")

