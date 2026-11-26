n = int(input())
nums = list(map(int,input().split()))

target = int(input())

# solution

hm = {}
count = 0
for j in range(n):
    matching_sub_arr = target - nums[j]
    if matching_sub_arr in hm:
        count += hm[matching_sub_arr]
    