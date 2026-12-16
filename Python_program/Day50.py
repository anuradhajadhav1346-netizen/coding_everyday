a=int(input("Enter any number :"))
fact=1
if a<0:
    print("give number is negative..")
elif a==0:
    print("Factorial is 0.")
else:
    for i in range(1,a+1):
        fact=fact*i
    print("Factorial of given number is :",fact)
