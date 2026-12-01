#-> Given an array of size “N” ; b[i] -> represents the happiness you will get by selecting the ith element 

# -> Task is to select K elements ; and maximize your happiness. 

n = int(input())
arr = list(map(int,input().split()))
k = int(input())


arr.sort()

ans = 0

for i in range(n-1, n-k-1,-1):
    ans += arr[i]

print(ans)
     