n = int(input())
nums = [int(input()) for _ in range(n)]
target = int(input())
count = 0
# for i in range(n):
#     for j in range(i+1,n):
#         for k in range(j+1,n):
#             if (nums[i] + nums[j] + nums[k])%target == 0:
#                 count = count + 1
hm = {}
for k in range(n):
    match = target - nums[k]%target
    match = match%target
    if match in hm:
        count += hm[match]
    for j in range(k):
        sum = nums[j] + nums[k]
        sum = sum%target
        hm[sum] = hm.get(sum,0) + 1
print(count)