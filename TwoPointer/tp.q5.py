# Given an array of all integers>=0 -> find the largest subarray whose sum is <= k 

n = int(input())
k = int(input())

arr = list(map(int,input().split()))

i = 0
largest = 0
sum = 0
for j in range(n):
    sum += arr[j]
    while sum > k:
        sum -= arr[i]
        i += 1
    largest = max(largest,j-i+1)

print(largest)