a=[10,40,30,20]
print(a)
for i in range(len(a)):
    for j in range(len(a)):
        if (a[i] < a[j]):
            temp=a[j]
            a[j]=a[i]
            a[i]=temp
print(a)


