n = int(input())
nums = [int(input()) for _ in range(n)]

target = int(input())
hm = {}
count = 0
for j in range(n):
    match = target-nums[j]%target
    match = match%target
    if match in hm:
        count = count + hm[match]
    hm[nums[j]%target] = hm.get(nums[j]%target,0) + 1
print(count)
