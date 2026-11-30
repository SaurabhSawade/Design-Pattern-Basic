# Problem :-> Given a sorted array of size N; find the number of quadruplets (i,j,k,l) such that -> a[i] + a[j] > k1 && a[k] + a[l] > k2  

# -> Will i < j < k < l -> Yes; 

# -> What is the nature of numbers in the array -> Both positive / negative

# -> Bound on array elements and k1,k2 -> abs(a[i],k1,k2)<=100000000;

# Input -> [1,1,1,1,2,2] 
# -> k1=1 
# -> k2=3
# -> 6 [1,2,5,6],[2,3,5,6],[3,4,5,6],[1,4,5,6],[1,3,5,6],[2,4,5,6]

# brute force will be n^4 which generate all the subarray

n = int(input())
k1 = int(input())
k2 = int(input())

arr = list(map(int,input().split()))

ans = 0
for j in range(1,n-2):
    c1 = 0
    for i in range(j):
        if arr[i] + arr[j] > k1:
            c1 += 1

    c2 = 0
    left = j+1
    right = n-1
    while left<right:
        if arr[left]+arr[right] > k2:
            c2 += right - left
            right -= 1
        else:
            left += 1

    ans += c1*c2

print(ans)