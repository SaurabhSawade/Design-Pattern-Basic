# Given an array, find two subarrays which are not intersecting but their combined sum should be maximum.  
# (Both the subarrays you select should not be empty) 

n = int(input())
arr =[0] + list(map(int,input().split())) + [0]

p = [0]*(n+2)
# p[0] = arr[0]
for i in range(1,n+1):
    p[i] = max(p[i-1] + arr[i],arr[i])

s_max = [0]*(n+2)
for i in range(n,0,-1):
    s_max[i] = max(arr[i],s_max[i+1]+arr[i])

s_max1 = [0]*(n+2)
for i in range(n,0,-1):
    s_max1[i]  = max(s_max[i],s_max1[i+1])

maximum = float('-inf')

for j in range(1,n):
    sum = p[j] + s_max1[j+1]
    maximum = max(maximum,sum)

print(maximum)