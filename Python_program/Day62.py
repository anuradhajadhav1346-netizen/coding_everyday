string= input("Enter string : ")
uppercase =0
lowercase =0
digit=0
symbol=0
for ch in string:
    if ch.isupper():
        uppercase +=1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digit+=1
    else:
        symbol += 1
print("Uppercase Letter in the string is :",uppercase)
print("Lowercase Letter in the string is : ",lowercase)
print("Digits in the string is : ",digit)
print("Symbols in the string is : ",symbol)
