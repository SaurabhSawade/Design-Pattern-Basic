#  Given an array of size N; and a target -> find the minimum number of operations needed to make all elements of array equal to target -> there are multiple target in order of Q;

n,q = map(int,input().split())

arr = list(map(int,input().split()))
query = list(map(int,input().split()))

total_sum = sum(arr)
prefix_sum = [0]*(n+1)
prefix_sum[0] = arr[0]
for i in range(n):
    prefix_sum[i] = prefix_sum[i-1] + arr[i]

for i in range(n):
    