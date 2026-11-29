n = int(input())
k = int(input())

nums = [0] + list(map(int,input().split()))

p = [0]*(n+1)

for i in range(1,n+1):
    p[i] = p[i-1] + nums[i]

hm = {}
hm[0] = 1

count = 0

for j in range(1,n+1):
    rhs = (p[j]%k - j%k + k)%k
    if rhs in hm:
        count += hm[rhs]
    hm[rhs] = hm.get(rhs,0) + 1

    if j - k + 1 >= 0:
        j2 = j - k + 1
        rhs2 = (p[j]%k -j2%k + k)%k
        hm[j2] = hm.get(j2,0) - 1

if k == 1:
    print("0")
else:
    print(count)