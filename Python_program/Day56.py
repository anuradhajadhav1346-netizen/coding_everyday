a=str(input("Enter string :"))
vowel=0
consenant=0
for i in a:
    if i=='a' or i=='e'or i=='i' or i=='o' or i=='u':
        vowel=vowel+1
    else:
        consenant=consenant+1
print("Total vowels are : ",vowel)
print("Total consenants are :",consenant)
