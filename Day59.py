l1=[10,20,30,10,40,20,50]
l2=[]
for i in l1:
    if i not in l2:
        l2.append(i)
print("Original list :", l1)
print("List after removing duplicates :",l2)