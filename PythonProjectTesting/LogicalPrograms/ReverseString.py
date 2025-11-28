import re

str="Prital"
revstr=str[::-1]
print(revstr)

#Remove white spaces

str1=("111"+"    Prital Chintawar    "+"111")
withoutstr1=str1.replace(" ","")
print(withoutstr1)

str2="abc@$&(*ABC123"
remJunk=re.sub(r'[^A-za-z0-9]','',str2)
print(remJunk)

strname="Prital"
revstrname=""
for i in range((len(strname)-1),-1,-1):
    revstrname = revstrname + strname[i]
print(revstrname)

