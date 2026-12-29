l1=[10,30,50,40,20,70]
n=len(l1)
print("Before sorting : ",l1)
for i in range(n):
    for j in range(0,n-1):
        if l1[j] > l1[j+1]:
            l1[j],l1[j+1]=l1[j+1],l1[j]
print("After sorting : ",l1)