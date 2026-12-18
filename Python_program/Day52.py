a=int(input("Enter any number :"))
digit=0
rev=0
temp=a
cnt=0
while a>0:
    digit=a%10
    cnt=cnt+1
    rev=(rev*10)+digit
    a//=10
print("The total digits in given number is :",cnt)
print("The reverse of given number :",rev)
if rev==temp:
    print("Given number is pallindrom..")
else:
    print("Given number is not pallindrom..")


