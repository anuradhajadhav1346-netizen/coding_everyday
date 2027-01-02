def find_missing_number(arr,n):
    expected_sum = n * (n+1)//2
    actual_sum=sum(arr)
    return expected_sum-actual_sum

arr=list(map(int,input("Enter the array elelments:").split()))
n=int(input("Enter the value of n:"))
print(find_missing_number(arr,n))