# Problem 2 :- Given an array of size “N” -> find the largest and shortest subarray[i…..j]  with sum equal to “K”-> In case the answer is not possible print (-1 -1)
# (Array is not sorted)
n = int(input())
nums = list(map(int,input().split()))
k = int(input())

prefix_subarray = [0]*n
prefix_subarray[0] = nums[0]
for i in range(1,n):
    prefix_subarray[i] = prefix_subarray[i-1] + nums[i]

hm1 = {}
hm1[0] = -1
hm2 = {}
hm2[0] = -1

min_length = 9e10
max_lenght = 0
for j in range(n):
    match = prefix_subarray[j] - k
    if match in hm1:
        i = hm1[match] + 1
        len = j - i + 1
        min_length = min(min_length,len)
    hm1[prefix_subarray[j]] = hm1.get(prefix_subarray[j],j) 

    if match in hm2:
        i = hm2[match] + 1
        len = j - i + 1
        max_lenght = max(max_lenght,len)

    if prefix_subarray[j] not in hm2:
        hm2[prefix_subarray[j]] = j

if max_lenght == 0:
    print(-1,-1)
else:
    print(min_length,max_lenght)