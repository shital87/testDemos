# file =open(r"C:\Users\pritalc\Desktop\Myfile")
with open(r"C:\Users\pritalc\Desktop\Myfile",'r') as reader:
    lines=reader.readlines()
    reversedlines=reversed(lines)
    with open(r"C:\Users\pritalc\Desktop\Myfile", 'w') as writer:
        for line in reversedlines:
            writer.write(line)
