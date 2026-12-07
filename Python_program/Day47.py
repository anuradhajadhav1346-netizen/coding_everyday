num=int(input("Enter any number :"))
temp=num
reverse=0
while num>0:
    digit=num%10
    reverse=(reverse*10+digit)
    num=num//10

if temp==reverse:
    print("Given number is palindrom")
else:
    print("Given number is not palindrom")