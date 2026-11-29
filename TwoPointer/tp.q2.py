# Number of subarrays whose count of distinct number <= K 

n = int(input())
k = int(input())
arr = list(map(int,input().split()))

i = 0
hm = {}
count = 0
for j in range(n):
    hm[arr[j]] = hm.get(arr[j],0) + 1
    l = len(hm)
    while l > k:
        hm[arr[i]] = hm.get(arr[i],0) -1
        if hm[arr[i]] == 0:
            del hm[arr[i]]
        i += 1
        l = len(hm)
    count += j-i + 1

print(count)
        