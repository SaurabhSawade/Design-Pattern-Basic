# Given an array of size “N” , find the subarray whose sum is maximum but at the same time size of that subarray should at-least be “k” (Note - If the answer is negative - print “0”) 

n = int(input())
arr = list(map(int,input().split()))
k = int(input("put the k value less than n:"))

prefix_max_subarray = [0]*n
prefix_max_subarray[0] = arr[0]

for i in range(1,n):
    prefix_max_subarray[i] = max(prefix_max_subarray[i-1]+arr[i],arr[i])

ans = 0

sum_of_k = 0
for i in range(k):
    sum_of_k += arr[i]  

for i in range(k,n):
    sum_of_k += arr[i]
    kmax = max(sum_of_k,sum_of_k + prefix_max_subarray[i-k+1])

    ans = max(ans,kmax)
    sum_of_k -= arr[k-i+1]

print(ans)