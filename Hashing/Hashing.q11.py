n = int(input())
nums = list(map(int,input().split()))

target = int(input())

# solution
p = [0]*n
p[0] = nums[0]

for i in range(1,n):
    p[i] = p[i-1] + nums[i]

hm = {}
count = 0
hm[0] = 1
for j in range(n):
    matching_sub_arr = p[j] - target
    if matching_sub_arr in hm:
        count += hm[matching_sub_arr]
    hm[p[j]] = hm.get(p[j],0) + 1
print(count)
    