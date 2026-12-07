# Modified Version : We are given ‘2’ arrays . Select some elements from both of these arrays (select a subset) such that:-

# --->1. Sum of those elements is maximum(Sum of the subset is maximum).

# --->2. No 2 elements in the subset should be consecutive.(Note:-If you select, say the 5th element from Array-1, then you are not allowed to select 4th element from either Array-1 or Array-2 nor are you allowed to select the 5th element from Array -2 all of them are considered consecutive :-) )

# Example:->

# Array 1(a1) : {1,5,3,21234}

# Array 2(a2) : {-4509,200,3,40}

# Answer:- (200+21234=21434)

n = int(input())

arr1 = list(map(int,input().split()))
arr2 = list(map(int,input().split()))

dp= [0]*n
dp[0] = max(arr1[0],arr2[0])

if n>1:
    dp[1] = max(arr1[1],arr2[1],dp[0])

for i in range(2,n):
    dp[i] = max(arr1[i]+dp[i-2],arr2[i] + dp[i-2],dp[i-1])

print(dp[n-1])