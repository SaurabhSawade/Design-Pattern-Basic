n = int(input())
nums = list(map(int,input().split()))
q = int(input())
prefix_array = [0]*n
prefix_array[0] = nums[0]
for i in range(1,n):
    prefix_array[i] = prefix_array[i-1] + nums[i]
value = 0
for _ in range(q):
    l,r = list(map(int,input().split()))
    if l == 0:
        value = prefix_array[r]
    else:
        value = prefix_array[r] - prefix_array[l-1]
    print(value)
