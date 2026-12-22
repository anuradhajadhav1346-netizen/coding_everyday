a=int(input("Enter any number :"))
digit=0
sum=0
temp=a
while a>0:
    digit=a%10
    sum=sum+(digit * digit * digit)
    a=a//10
if a==sum:
    print("Given number is Armstrong number..")
else:
    print("Given number is not Armstrong number..")