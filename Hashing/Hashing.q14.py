# Problem 5 :- Given an array of size “N” -> find the largest subarray[i…j] whose bit-wise Xor is “K” 

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

prefix_xor = [0]*n
prefix_xor[0] = arr[0]
for i in range(1,n):
    prefix_xor[i] = prefix_xor[i-1]^arr[i]

hm = {}
hm[0] = -1
max_len = 0

for j in range(n):
    match = prefix_xor[j]^k
    if match in hm:
        i = hm[match] + 1
        max_len = max(max_len,j-i+1)
    if prefix_xor[j] not in hm:
        hm[prefix_xor[j]] = j


print(max_len)