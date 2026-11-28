n = int(input())
nums = list(map(int,input().split()))

mp = {}

for num in nums:
    mp[num] = mp.get(num,0) + 1

heigths = sorted(mp,reverse=True)

steps = 0
k = 0
for i in range(len(heigths)-1):
    k += mp[heigths[i]]
    steps += k

print(steps)    