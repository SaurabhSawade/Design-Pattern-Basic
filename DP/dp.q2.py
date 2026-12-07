#Here we go :   Given an array of integers(positive as well as negative) ,select some elements from this array(select a subset) such that:-

# 1. Sum of those elements is maximum(Sum of the subset is maximum) .

# 2. No two elements in the subset should be consecutive.

# Example :- {2,4,6,7,8}

# Answer:- {2+6+8=16}

n = int(input())
arr = list(map(int,input().split()))

dp = [0]*n
dp[0] = arr[0]
if n>1:
    dp[1] = max(dp[1],dp[2])

for i in range(2,n):
    dp[i] = max(arr[i]+dp[i-2],dp[i-1])

print(dp[n-1])