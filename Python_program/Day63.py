my_list=list(map(int , input("Enter list elements separated by space: ").split()))
frequency={}
for item in my_list:
    if item in frequency:
        frequency[item] +=1
    else:
        frequency[item]=1
print("frequency count: ",frequency)