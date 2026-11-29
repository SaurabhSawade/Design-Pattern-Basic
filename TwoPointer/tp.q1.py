# Number of subarrays whose sum <= K 
# (All numbers in the array>=0) 

# brute force will be generating all the sub array and count ++ in the condition 

n = int(input())
k = int(input())
nums = list(map(int,input().split()))

i= 0
j = 0
sum = 0
count = 0
while j >=i and j < n:
    sum += nums[j]
    while sum > k:
        sum -= nums[i]
        i += 1

    count += j-i + 1
    j += 1

print(count)