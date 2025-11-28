file =open(r"C:\Users\pritalc\Desktop\Myfile")
#print(file.read())
# print(file.readline())
# print(file.readline())

# to read the file line one by one
# line=file.readline()
# while line!="":
#     print(line)
#     line=file.readline()


# to read whole lines by readlines and add everything in a list and then traverse in the list
lines=file.readlines()
# print(lines[0])
for i in lines:
    print(i)

file.close()