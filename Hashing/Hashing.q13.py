# Problem 4 :- Given an array of size “N” -> count the number of subarrays[i…j] whose bit-wise Xor is “K” 

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

prefix_xor = [0]*n
prefix_xor[0] = arr[0]
for i in range(1,n):
    prefix_xor[i] = prefix_xor[i-1]^arr[i]

hm = {}
hm[0] = 1
count = 0

for j in range(n):
    match = prefix_xor[j]^k
    if match in hm:
        count += hm[match]
    hm[match] = hm.get(match,0) + 1

print(count)