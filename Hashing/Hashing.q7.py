n = int(input())
nums = [int(input()) for _ in range(n)]

target = int(input())
hm = {}
count = 0
for j in range(n):
    match1 = target-nums[j]
    match2 = -1*target - nums[j]
    if match1 in hm:
        count = count + hm[match1]
    if match2 in hm:
        count = count + hm[match2]
    hm[nums[j]] = hm.get(nums[j],0) + 1
print(count)
