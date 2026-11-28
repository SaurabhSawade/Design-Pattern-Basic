# Follow up :- Given an array of size “N” , find the subarray whose sum is maximum but at the same time size of that subarray should be divisible by “k” 

n = int(input())
arr = list(map(int,input().split()))
k = int(input())

sum_in_range_k = 0
for i in range(k):
    sum_in_range_k += arr[i]

kmax = [0]*n
answer = 0
 
for i in range(k, n):
    sum_in_range_k += arr[i]
    kmax[i] = max(sum_in_range_k, sum_in_range_k + kmax[i - k])
 
    answer = max(answer, kmax[i])
 
    sum_in_range_k -= arr[i - k + 1]
 
print(answer)