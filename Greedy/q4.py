# https://codeforces.com/contest/1151/problem/D

n = int(input())

a = [0]
b = [0]

for i in range(n):
    x, y = map(int, input().split())
    a.append(x)
    b.append(y)

dissatisfaction = 0

c = []
for i in range(1,n+1):
    cal = a[i]-b[i]

    c.append((cal,i))

c.sort(reverse=True)

for j in range(1,n+1):
    idx = c[j-1][1]
    dissatisfaction += a[idx]*(j-1) + b[idx]*(n-j)

print(dissatisfaction)
