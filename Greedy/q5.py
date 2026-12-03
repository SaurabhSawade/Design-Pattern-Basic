#  Given an array of size N; and a target -> find the minimum number of operations needed to make all elements of array equal to target -> there are multiple target in order of Q;


n,q = map(int,input().split())

arr = list(map(int,input().split()))
query = list(map(int,input().split()))

arr.sort()

total_sum = sum(arr)

prefix_sum = [0]*(n+1)

for i in range(n):
    prefix_sum[i+1] = prefix_sum[i] + arr[i]


def left_part(arr,target,left,right):
    while left < right:
        mid = (left+right)//2

        if arr[mid] <= target:
            left = mid+1
        else:
            right = mid

    return left


ans = []

for i in range(q):
    target = query[i]

    point = left_part(arr,target,0,n)

    t1 = target*point - prefix_sum[point]

    t2 = total_sum - prefix_sum[point] - target*(n-point)

    ans.append(t1+t2)

print(*ans)
