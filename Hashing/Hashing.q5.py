# Given an array “nums” of size “N” - find the total number of pairs(i,j) [i<j] such that nums[i] + nums[j] = target 

# n = int(input())
# array = [int(input()) for _ in range(n)]
# target = int(input())
# count = 0
# for i in range(n):
#     for j in range(i+1,n):
#         if array[i] + array[j] == target:
#             count = count +1
# print(count)

n = int(input())
nums = [int(input()) for _ in range(n)]

target = int(input())
hm = {}
count = 0
for i in range(n):
    match = target+nums[i]
    if match in hm:
        count = count + hm[match]
    hm[nums[i]] = hm.get(nums[i],0) + 1
print(count)
